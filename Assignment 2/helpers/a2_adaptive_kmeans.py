"""Exercise 2 - adaptive mean thresholding and K-means on RGB values."""
import numpy as np
import cv2


def adaptive_mean(gray, block_size, C=5, invert=True):
    """Adaptive MEAN threshold with window block_size (odd) and constant C. Returns (H, W) uint8 mask {0, 255}."""
    assert block_size % 2 == 1, f"block_size must be odd"
    assert gray.ndim == 2, f"Input must be a grayscale image"
    assert block_size > 1, f"block_size must be greater than 1"
    assert C >= 0, f"C must be non-negative"

    if invert:
        thresh_type = cv2.THRESH_BINARY_INV
    else:
        thresh_type = cv2.THRESH_BINARY

    return cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, thresh_type, block_size, C)


def kmeans_colors(bgr, K, attempts=5, seed=0):
    """K-means on the RGB values of every pixel. Returns (labels (H, W) int32, centers (K, 3) float32 RGB, compactness float)."""
    assert bgr.ndim == 3 and bgr.shape[2] == 3, f"Input must be a BGR image"
    assert K > 0, f"K must be positive"

    cv2.setRNGSeed(seed)
    Z = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).reshape(-1, 3).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 1.0)
    compactness, labels, centers = cv2.kmeans(Z, K, None, criteria, attempts, cv2.KMEANS_PP_CENTERS)
    labels = labels.reshape(bgr.shape[:2])
    return labels, centers, compactness


def clusters_to_mask(labels, selected):
    """(H, W) uint8 mask {0, 255}: 255 where labels is one of `selected`."""
    mask = np.zeros_like(labels, dtype=np.uint8)
    for s in selected:
        mask[labels == s] = 255
    return mask
