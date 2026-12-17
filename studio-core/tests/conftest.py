"""Synthetic 'phone photo' fixtures. Expected values are hand-chosen literals."""
import numpy as np
import pytest


def shaded_page(h=400, w=300, dark=110, bright=245, line_value=30):
    """Greyscale page lit unevenly left->right, with a cross of 3px lines."""
    ramp = np.linspace(dark, bright, w, dtype=np.float32)
    page = np.tile(ramp, (h, 1))
    page[h // 2 - 1 : h // 2 + 2, 20 : w - 20] = line_value   # horizontal line
    page[20 : h - 20, w // 2 - 1 : w // 2 + 2] = line_value   # vertical line
    return page.astype(np.uint8)


@pytest.fixture
def page():
    return shaded_page()


# Page corners (x, y) in a 500x600 photo, ordered TL, TR, BR, BL — a tilted sheet.
PAGE_CORNERS = [(80, 60), (420, 90), (440, 540), (60, 520)]


def photo_of_page(corners=PAGE_CORNERS, h=600, w=500, table=40, paper=225):
    import cv2

    img = np.full((h, w), table, np.uint8)
    cv2.fillPoly(img, [np.array(corners, np.int32)], paper)
    cv2.line(img, (200, 250), (300, 330), 20, 3)  # a stroke on the sheet
    return img


@pytest.fixture
def photo():
    return photo_of_page()
