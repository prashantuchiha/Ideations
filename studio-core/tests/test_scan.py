import numpy as np

from studio import scan


def line_mask(h=400, w=300):
    m = np.zeros((h, w), bool)
    m[h // 2 - 1 : h // 2 + 2, 20 : w - 20] = True
    m[20 : h - 20, w // 2 - 1 : w // 2 + 2] = True
    return m


def test_flatten_lighting_makes_shadowed_paper_uniformly_white(page):
    flat = scan.flatten_lighting(page)
    paper = flat[~line_mask()]
    # input paper ranges 110..245 across the page; output must be near-white everywhere
    assert paper.min() >= 235
    assert paper.std() < 4


def test_flatten_lighting_keeps_lines_dark_even_in_the_shadow(page):
    flat = scan.flatten_lighting(page)
    # the left end of the horizontal line sits in the darkest region (paper ~110)
    assert flat[200, 25] <= 80
    assert flat[line_mask()].max() <= 120


def _values(vals):
    return np.array([vals], dtype=np.uint8)


def test_line_layer_makes_paper_and_paper_texture_fully_transparent():
    rgba = scan.to_line_layer(_values([255, 240, 231]))
    assert rgba.shape == (1, 3, 4)
    assert rgba[0, :, 3].tolist() == [0, 0, 0]


def test_line_layer_makes_ink_opaque_and_black():
    rgba = scan.to_line_layer(_values([30, 60]))
    assert rgba[0, :, 3].tolist() == [255, 255]
    assert rgba[0, :, :3].max() == 0


def test_line_layer_keeps_pencil_greys_as_partial_opacity():
    # 145 is halfway between the default black point (60) and white point (230)
    alpha = scan.to_line_layer(_values([145]))[0, 0, 3]
    assert 125 <= alpha <= 131


def test_line_layer_binary_mode_has_no_partial_opacity():
    alpha = scan.to_line_layer(_values([255, 200, 145, 100, 30]), binary=True)[0, :, 3]
    assert set(alpha.tolist()) <= {0, 255}
    assert alpha.tolist() == [0, 0, 255, 255, 255]


from conftest import PAGE_CORNERS  # noqa: E402


def test_find_page_returns_the_four_sheet_corners_in_tl_tr_br_bl_order(photo):
    corners = scan.find_page(photo)
    assert corners is not None
    assert np.abs(np.asarray(corners) - np.asarray(PAGE_CORNERS)).max() <= 6


def test_find_page_returns_none_when_the_photo_is_already_just_paper(page):
    assert scan.find_page(page) is None


def test_rectify_crops_to_the_sheet_with_no_table_left_at_the_edges(photo):
    out = scan.rectify(photo, PAGE_CORNERS)
    # longest horizontal edge (bottom) ~380.5px, longest vertical edge (left) ~460.4px
    h, w = out.shape
    assert 375 <= w <= 386 and 455 <= h <= 466
    border = np.concatenate([out[3, 3:-3], out[-4, 3:-3], out[3:-3, 3], out[3:-3, -4]])
    assert border.min() >= 200   # paper (225), not table (40)


from PIL import Image  # noqa: E402

from conftest import photo_of_page  # noqa: E402


def test_load_gray_applies_phone_exif_rotation(tmp_path):
    # stored 20 wide x 40 tall: left half black, right half white
    arr = np.full((40, 20), 255, np.uint8)
    arr[:, :10] = 0
    exif = Image.Exif()
    exif[0x0112] = 6  # Orientation: display rotated 90° clockwise
    path = tmp_path / "phone.jpg"
    Image.fromarray(arr).save(path, exif=exif, quality=95)

    gray = scan.load_gray(path)
    assert gray.shape == (20, 40)            # now landscape
    assert gray[:8].mean() < 40              # black moved to the top
    assert gray[-8:].mean() > 215


def _save_photo(tmp_path, name="sketch.png"):
    path = tmp_path / name
    Image.fromarray(photo_of_page()).save(path)
    return path


def test_scan_file_writes_a_transparent_line_layer_of_the_straightened_sheet(tmp_path):
    out = scan.scan_file(_save_photo(tmp_path), tmp_path / "out.png")
    img = Image.open(out)
    assert img.mode == "RGBA"
    assert 375 <= img.width <= 386 and 455 <= img.height <= 466
    alpha = np.asarray(img)[..., 3]
    assert alpha[10, 10] == 0 and alpha[-10, -10] == 0      # paper -> transparent
    assert (alpha > 200).sum() >= 150                       # the stroke survived (~3px x ~130px)


def test_scan_file_resizes_to_target_width_keeping_aspect(tmp_path):
    out = scan.scan_file(_save_photo(tmp_path), tmp_path / "out.png", width=800)
    img = Image.open(out)
    assert img.width == 800
    assert 955 <= img.height <= 980   # ~460 * 800/381




def test_flatten_lighting_keeps_large_filled_areas_dark_on_high_res_photos():
    # 900x1200 photo with a 50x50 solid ink area (e.g. black hair), even lighting
    img = np.full((900, 1200), 230, np.uint8)
    img[400:450, 600:650] = 30
    flat = scan.flatten_lighting(img)
    assert flat[425, 625] <= 80


def test_flatten_lighting_keeps_a_big_solid_fill_dark_through_its_centre():
    # 150x200 px solid fill in a 900x1200 photo (like the hair block in a real sketch)
    img = np.full((900, 1200), 230, np.uint8)
    img[300:450, 500:700] = 30
    flat = scan.flatten_lighting(img)
    assert flat[300:450, 500:700].max() <= 80


def test_camera_noise_on_blank_paper_does_not_leave_faint_specks(page):
    rng = np.random.default_rng(1)
    noisy = np.clip(page.astype(np.float32) + rng.normal(0, 6, page.shape), 0, 255).astype(np.uint8)
    alpha = scan.to_line_layer(scan.flatten_lighting(noisy))[..., 3]
    paper_alpha = alpha[~line_mask()]
    assert (paper_alpha > 0).mean() <= 0.005   # at most 0.5% of paper pixels non-transparent


def test_flatten_lighting_handles_a_12mp_phone_photo_quickly():
    import time

    img = np.full((4000, 3000), 220, np.uint8)
    img[1000:1010, 500:2500] = 40
    t0 = time.perf_counter()
    scan.flatten_lighting(img)
    assert time.perf_counter() - t0 < 2.0   # generous bound; ~10x slower without downscaling
