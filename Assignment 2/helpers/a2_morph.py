"""Exercise 3 - opening, closing and connected-component area filtering of a binary mask."""
import numpy as np
import cv2


def make_se(shape, size):
    """'rect' | 'ellipse' | 'cross', odd size -> (size, size) uint8 structuring element."""
    assert size % 2 == 1, "size must be odd"
    if shape == 'rect':
        return cv2.getStructuringElement(cv2.MORPH_RECT, (size, size))
    elif shape == 'ellipse':
        return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size))
    elif shape == 'cross':
        return cv2.getStructuringElement(cv2.MORPH_CROSS, (size, size))
    else:
        raise ValueError(f"Unknown shape: {shape}")


def open_mask(mask, se):
    """Morphological opening of a 0/255 mask. Returns (H, W) uint8 0/255."""
    assert mask.ndim == 2 and mask.dtype == np.uint8, "Input must be a 2D uint8 array"
    return cv2.morphologyEx(mask, cv2.MORPH_OPEN, se)


def close_mask(mask, se):
    """Morphological closing of a 0/255 mask. Returns (H, W) uint8 0/255."""
    assert mask.ndim == 2 and mask.dtype == np.uint8, "Input must be a 2D uint8 array"
    return cv2.morphologyEx(mask, cv2.MORPH_CLOSE, se)


def component_areas(mask):
    """Analysis helper. Sorted 1-D int array of the areas of the 8-connected foreground components."""
    assert mask.ndim == 2 and mask.dtype == np.uint8, "Input must be a 2D uint8 array"
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    areas = stats[1:, cv2.CC_STAT_AREA]  # skip background
    return np.sort(areas)


def area_filter(mask, min_area):
    """Keep only 8-connected components with area >= min_area, unchanged. Returns (H, W) uint8 0/255."""
    assert mask.ndim == 2 and mask.dtype == np.uint8, "Input must be a 2D uint8 array"
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    keep_ids = 1 + np.flatnonzero(stats[1:, cv2.CC_STAT_AREA] >= min_area)
    kept = np.isin(labels, keep_ids).astype(np.uint8) * 255
    return kept
