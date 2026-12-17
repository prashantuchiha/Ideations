"""Turn a phone photo of a paper sketch into a clean, transparent line layer."""

import cv2
import numpy as np


def flatten_lighting(gray: np.ndarray, kernel: int | None = None) -> np.ndarray:
    """Remove uneven lighting so the paper becomes uniformly white.

    The background (paper + shadows) is estimated with a morphological closing,
    which erases dark marks smaller than ``kernel`` px, then smoothed. Dividing
    by it leaves only the marks, independent of how the page was lit.
    The default kernel scales with the image (1/5 of the short side, min 31 px)
    so filled ink areas on high-resolution phone photos are not washed out.
    """
    if kernel is None:
        kernel = max(31, min(gray.shape) // 5)
    # Lighting is low-frequency, so estimate it at ~600 px on the short side:
    # same result, ~100x less work on a 12 MP photo.
    h, w = gray.shape
    scale = min(1.0, 600.0 / min(h, w))
    small = gray if scale == 1.0 else cv2.resize(gray, (round(w * scale), round(h * scale)), interpolation=cv2.INTER_AREA)
    ks = max(3, int(round(kernel * scale)) | 1)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks, ks))
    # Pad by replication first: near the image edge a truncated erosion window
    # would otherwise overestimate the background and grey out the paper there.
    r = ks // 2 + 1
    padded = cv2.copyMakeBorder(small, r, r, r, r, cv2.BORDER_REPLICATE)
    background = cv2.morphologyEx(padded, cv2.MORPH_CLOSE, k)[r:-r, r:-r]
    background = cv2.GaussianBlur(background, (0, 0), 2, borderType=cv2.BORDER_REPLICATE)
    if scale != 1.0:
        background = cv2.resize(background, (w, h), interpolation=cv2.INTER_LINEAR)
    ratio = gray.astype(np.float32) / np.maximum(background.astype(np.float32), 1.0)
    # The closing tracks the *brightest* grains, so typical paper lands slightly
    # below 1.0. Paper is the majority of a sketch: map its median back to white.
    ratio /= max(float(np.median(ratio)), 1e-6)
    # Camera noise: measure the paper's spread robustly (MAD) and lift everything
    # within 3 sigma of white to white, so grain does not become faint specks.
    # No spatial filtering, so thin strokes keep their full sharpness.
    paper = ratio[ratio > 0.8]
    if paper.size:
        sigma = 1.4826 * float(np.median(np.abs(paper - 1.0)))
        ratio /= max(1.0 - 3.0 * sigma, 0.5)
    return np.clip(ratio * 255.0, 0, 255).astype(np.uint8)


def to_line_layer(
    flat: np.ndarray,
    black_point: int = 60,
    white_point: int = 230,
    binary: bool = False,
) -> np.ndarray:
    """Convert a flattened greyscale image into a black RGBA line layer.

    Darkness becomes opacity: values >= ``white_point`` (paper, texture) are fully
    transparent, values <= ``black_point`` (ink) fully opaque, pencil greys in
    between partially opaque. ``binary=True`` snaps to 0/255 at the midpoint.
    """
    v = flat.astype(np.float32)
    if binary:
        alpha = np.where(v <= (black_point + white_point) / 2, 255.0, 0.0)
    else:
        alpha = (white_point - v) / float(white_point - black_point) * 255.0
    rgba = np.zeros(flat.shape + (4,), dtype=np.uint8)
    rgba[..., 3] = np.clip(np.rint(alpha), 0, 255).astype(np.uint8)
    return rgba


def _order_corners(pts: np.ndarray) -> np.ndarray:
    """Order 4 points as top-left, top-right, bottom-right, bottom-left."""
    pts = pts.reshape(4, 2).astype(np.float32)
    s = pts.sum(axis=1)
    d = np.diff(pts, axis=1).ravel()  # y - x
    return np.array([pts[s.argmin()], pts[d.argmin()], pts[s.argmax()], pts[d.argmax()]])


def find_page(gray: np.ndarray, min_area_frac: float = 0.2):
    """Find the sheet of paper in a photo; return its 4 corners (TL, TR, BR, BL) or None.

    The sheet is the largest bright quadrilateral that does not touch the image
    border. If the photo is already cropped to the paper, there is no such shape
    and None is returned (callers then skip perspective correction).
    """
    h, w = gray.shape
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    _, mask = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for c in sorted(contours, key=cv2.contourArea, reverse=True):
        if cv2.contourArea(c) < min_area_frac * h * w:
            break
        x, y, bw, bh = cv2.boundingRect(c)
        if x <= 2 or y <= 2 or x + bw >= w - 2 or y + bh >= h - 2:
            continue  # touches the frame: not a whole sheet lying on a table
        approx = cv2.approxPolyDP(c, 0.02 * cv2.arcLength(c, True), True)
        if len(approx) == 4:
            return _order_corners(approx).round().astype(int).tolist()
    return None


def rectify(img: np.ndarray, corners) -> np.ndarray:
    """Warp the sheet given by corners (TL, TR, BR, BL) to a flat rectangle.

    Output size uses the longer of each pair of opposite edges, so no resolution is lost.
    """
    tl, tr, br, bl = np.asarray(corners, dtype=np.float32)
    w = int(round(max(np.linalg.norm(tr - tl), np.linalg.norm(br - bl))))
    h = int(round(max(np.linalg.norm(bl - tl), np.linalg.norm(br - tr))))
    dst = np.array([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]], dtype=np.float32)
    m = cv2.getPerspectiveTransform(np.array([tl, tr, br, bl]), dst)
    return cv2.warpPerspective(img, m, (w, h), flags=cv2.INTER_CUBIC)


def load_gray(path) -> np.ndarray:
    """Load an image as greyscale, applying the phone's EXIF rotation."""
    from PIL import Image, ImageOps

    with Image.open(path) as im:
        return np.asarray(ImageOps.exif_transpose(im).convert("L"))


def scan_file(src, dst, width: int | None = None, binary: bool = False, straighten: bool = True):
    """Photo of a paper sketch -> transparent PNG line layer, ready to import into Krita.

    Steps: EXIF rotation -> find & straighten the sheet (if visible) -> flatten
    lighting -> darkness to opacity -> optional resize to ``width`` px.
    Returns the output path.
    """
    from pathlib import Path

    from PIL import Image

    gray = load_gray(src)
    if straighten:
        corners = find_page(gray)
        if corners is not None:
            gray = rectify(gray, corners)
    rgba = to_line_layer(flatten_lighting(gray), binary=binary)
    img = Image.fromarray(rgba, "RGBA")
    if width and width != img.width:
        height = round(img.height * width / img.width)
        img = img.resize((width, height), Image.LANCZOS)
    dst = Path(dst)
    img.save(dst)
    return dst
