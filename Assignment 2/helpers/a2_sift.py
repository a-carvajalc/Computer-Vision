"""Exercise 5 - SIFT keypoint selection, descriptors, distance matrices and matching under image changes."""
import numpy as np
import cv2
import math


def detect_sorted(gray, sift: cv2.SIFT):
    """SIFT keypoints of `gray`, sorted by response, highest first (list of cv2.KeyPoint)."""
    assert gray.ndim == 2, "Input image must be grayscale"
    assert sift is not None, "SIFT detector must be provided"

    keypoints = sift.detect(gray, None)
    rank = sorted(keypoints, key=lambda kp: kp.response, reverse=True)
    return rank


def select_spread(keypoints: list[cv2.KeyPoint], n=8, min_dist=40):
    """Greedy: from a sorted list keep each keypoint at >= min_dist px from all kept ones, up to n. Same objects."""
    assert keypoints, "Keypoints list must not be empty"
    assert n > 0, "Number of keypoints to select must be positive"
    assert min_dist >= 0, "Minimum distance must be non-negative"
    assert all(isinstance(kp, cv2.KeyPoint) for kp in keypoints), "All elements must be cv2.KeyPoint instances"

    selected = []
    for kp in keypoints:
        if len(selected) == n:
            break
        if all(np.hypot(kp.pt[0]-s.pt[0], kp.pt[1]-s.pt[1]) >= min_dist for s in selected):
            selected.append(kp)
    return selected



def l2_normalize(desc: np.ndarray):
    """Rows divided by their Euclidean norm. float32."""
    assert desc.ndim == 2, "Descriptor array must be 2D"

    norm = np.linalg.norm(desc, axis=1, keepdims=True)
    norm[norm == 0] = 1
    return (desc / norm).astype(np.float32)


def describe(gray: np.ndarray, keypoints: list[cv2.KeyPoint], sift: cv2.SIFT):
    """(len(keypoints), 128) float32 L2-normalised SIFT descriptors of `gray` at these keypoints."""
    assert gray.ndim == 2, "Input image must be grayscale"
    assert sift is not None, "SIFT detector must be provided"
    assert keypoints, "Keypoints list must not be empty"

    computedKeypoints, desc = sift.compute(gray, keypoints)
    if len(computedKeypoints) != len(keypoints):
        print(f"Computed {len(computedKeypoints)} keypoints, descriptor shape: {desc.shape}")

    return l2_normalize(desc)


def distance_matrix(A, B):
    """(n, k), (m, k) -> (n, m) Euclidean distances, no Python loops."""
    assert A.ndim == 2 and B.ndim == 2, "Input arrays must be 2D"
    assert A.shape[1] == B.shape[1], "Input arrays must have the same number of columns"

    diff = A[:, None, :] - B[None, :, :]          # (n, m, k): every pair of rows
    return np.sqrt((diff ** 2).sum(axis=2)).astype(np.float32)


def match_nearest(D_trans: np.ndarray, D_orig: np.ndarray):
    """(matches, n_correct, dist): closest original for each transformed row; correct when matches[i] == i."""
    assert D_trans.ndim == 2 and D_orig.ndim == 2, "Input arrays must be 2D"
    assert D_trans.shape[1] == D_orig.shape[1], "Input arrays must have the same number of columns"

    dist = distance_matrix(D_trans, D_orig)
    matches = np.argmin(dist, axis=1)
    n_correct = sum(matches[i] == i for i in range(len(matches)))
    return matches, n_correct, dist

def intensity_transform(gray: np.ndarray, gain=1.12, offset=14):
    """clip(gain * I + offset, 0, 255) computed in float, returned as uint8."""
    assert gray.ndim == 2, "Input image must be grayscale"
    transformed = np.clip(gain * gray.astype(np.float32) + offset, 0, 255)
    return transformed.astype(np.uint8)


def blur(gray: np.ndarray, sigma: float):
    """Gaussian blur with standard deviation sigma (kernel size from sigma). uint8."""
    assert gray.ndim == 2, "Input image must be grayscale"
    ksize = math.ceil(6 * sigma + 1)  # ensure odd kernel size
    if ksize % 2 == 0:
        ksize += 1
    return cv2.GaussianBlur(gray, (ksize, ksize), sigma)
