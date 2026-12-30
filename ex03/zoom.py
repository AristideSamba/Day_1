import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load

def zoom(path: str = "animal.jpeg", size: int = 400) -> np.ndarray:
    img = ft_load(path)
    if img is None or img.ndim < 2:
        raise ValueError("Image invalide ou vide.")

    height, width = img.shape[0], img.shape[1]
    if height < size or width < size:
        raise ValueError(f"Image trop petite ({width}x{height} pour un zoom {size}.")

    top = (height - size) // 2
    left = (width - size) // 2
    patch = img[top : top +size, left : left + size]

    if patch.ndim == 3 and patch.shape[2] >= 3:
        gray = np.mean(patch[:, :, :3], axis=2)
    else:
        gray = patch.squeeze()

    zoomed = np.expand_dims(gray.astype(np.uint8), axis=-1)

    print(f"New shape after slicing: {zoomed.shape}")
    print(zoomed)

    plt.figure(figsize=(6, 6))
    plt.imshow(zoomed[:, :, 0], cmap="gray")
    plt.title("Zoomed image")
    plt.xlabel("X (pixels)")
    plt.ylabel("Y (pixels)")
    plt.tight_layout()
    plt.show()

    return zoomed
