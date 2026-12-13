"""Exercise 1a - global thresholding: a manual threshold and Otsu's method."""
import numpy as np
import cv2


def threshold_manual(gray, T, invert=True):
    """(H, W) uint8 grey -> (H, W) uint8 mask {0, 255}. invert=True: foreground is f <= T, else f > T."""

    assert gray.ndim == 2 and gray.dtype == np.uint8, "Input must be a 2D uint8 array"

    if invert:
        mask = np.where(gray <= T, 255, 0).astype(np.uint8)
    else:
        mask = np.where(gray > T, 255, 0).astype(np.uint8)
    return mask


def threshold_otsu(gray, invert=True):
    """Otsu's threshold. Returns (T, mask) with mask (H, W) uint8 {0, 255}, same polarity rule as threshold_manual."""

    assert gray.ndim == 2 and gray.dtype == np.uint8, "Input must be a 2D uint8 array"
    T, mask = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    if invert:
        mask = np.where(gray <= T, 255, 0).astype(np.uint8)
    else:
        mask = np.where(gray > T, 255, 0).astype(np.uint8)
    return T, mask
