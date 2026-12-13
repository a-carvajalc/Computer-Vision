"""Exercise 4 - Haralick texture features from grey-level co-occurrence matrices."""
import numpy as np
from skimage.feature import graycomatrix, graycoprops


def extract_patch(gray, size=128, top_left=None, rng=None):
    """(patch (size, size), (row, col)). Manual top_left, or a random top-left inside the image if top_left is None."""
    if top_left is not None:
        r0, c0 = top_left
    else:
        if rng is None:
            rng = np.random.default_rng()
        r0 = int(rng.integers(0, gray.shape[0] - size + 1))
        c0 = int(rng.integers(0, gray.shape[1] - size + 1))
    patch = gray[r0:r0 + size, c0:c0 + size]
    return patch, (r0, c0)


def quantize(patch, levels=16):
    """0..255 -> 0..levels-1 with equal-width bins, uint8."""
    return (patch.astype(np.uint16) * levels // 256 ).astype(np.uint8)


def glcm_features(q, distances=(1, 5), angles_deg=(0, 45, 90, 135),
                  props=("contrast", "homogeneity", "energy"), levels=16):
    """Symmetric, normalised GLCMs -> {prop: (n_distances, n_angles) array}. Angles in degrees."""
    assert q.ndim == 2, "Input must be a 2D array"
    assert q.dtype == np.uint8, "Input must be of type uint8"
    assert q.max() < levels, "Input values must be less than the number of levels"
    assert all(p in ("contrast", "homogeneity", "energy") for p in props), "Invalid property in props"
    G = graycomatrix(q, distances=distances, angles=np.deg2rad(angles_deg), levels=levels, symmetric=True, normed=True)
    feats = {p: graycoprops(G, p) for p in props}
    return feats


def average_over_angles(features):
    """{prop: (n_d, n_a)} -> {prop: (n_d,)}, mean over the angles."""
    return {p: v.mean(axis=1) for p, v in features.items()}
