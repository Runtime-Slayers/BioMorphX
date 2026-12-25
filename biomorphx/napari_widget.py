from __future__ import annotations
from typing import TYPE_CHECKING
import numpy as np
import biomorphx as bmx

if TYPE_CHECKING:
    import napari.types


def run_mbsp_filter(
    image: "napari.types.ImageData",
) -> "napari.types.ImageData":
    """Apply the 4-Stage Mechano-Beltrami Stress-Percolation (MBSP) filter."""
    arr = np.asarray(image, dtype=float)
    if arr.ndim == 3:
        if arr.shape[-1] in (3, 4):
            # 2D RGB / RGBA image -> grayscale
            arr = arr[..., :3].mean(axis=-1)
        else:
            # 3D Z-stack (Z, Y, X) -> 2D max-intensity projection
            arr = arr.max(axis=0)

    result = bmx.mbsp_filter_and_quantify(arr)
    filtered = result.get("filtered_image", result.get("enhanced_image", arr))
    return np.asarray(filtered)
