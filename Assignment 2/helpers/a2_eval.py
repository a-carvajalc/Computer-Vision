"""Exercise 1b - evaluation of masks (IoU, 8-connected components) and two analysis tools."""
import numpy as np
import cv2


def iou(mask, ref):
    """Intersection over Union of two 0/255 masks of the same shape (foreground = values > 0). Returns a float."""
    assert mask.shape == ref.shape, "Masks must have the same shape"
    mask_fg = mask > 0
    ref_fg = ref > 0
    intersection = np.logical_and(mask_fg, ref_fg).sum()
    union = np.logical_or(mask_fg, ref_fg).sum()
    return intersection / union if union > 0 else 0.0


def count_components(mask):
    """Number of foreground connected components, 8-connectivity, background excluded."""
    assert mask.ndim == 2 and mask.dtype == np.uint8, "Input must be a 2D uint8 array"
    num_labels, labels = cv2.connectedComponents(mask, connectivity=8)
    return num_labels - 1  # exclude background


def evaluate(mask, ref):
    """{'IoU': float, 'CC': int} for one mask."""
    assert mask.shape == ref.shape, "Masks must have the same shape"
    return {'IoU': iou(mask, ref), 'CC': count_components(mask)}
