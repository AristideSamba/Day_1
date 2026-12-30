import numpy as np
from pathlib import Path
import PIL.Image


def ft_load(path: str) -> np.ndarray:
    if not isinstance(path, str):
        raise TypeError("Type incorrect.")
    if not path.strip():
        raise ValueError("Valeur incorrecte : le chemin ne peut être vide.")

    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError("Fichier non trouvé.")
    if p.suffix.lower() not in (".jpg", ".jpeg"):
        raise ValueError("Format incorrect.")

    try:
        with PIL.Image.open(p) as img:
            with img.convert("RGB") as rgb_img:
                arr = np.asarray(rgb_img)
    except (OSError, PIL.UnidentifiedImageError) as exc:
        raise ValueError(f"Impossible de charger l'image : {exc}") from exc

    print(f"The shape of image is: {arr.shape}")
    print(arr)

    return arr