import numpy as np
from pathlib import Path
import PIL.Image


def ft_load(path: str) -> np.ndarray:
    if type(path) is not str:
        raise TypeError("Type incorrecte.")
    if not path.strip():
        raise ValueError("Valeur incorrecte: le chemin ne peut être vide.")

    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError("Fichier non trouvé.")
    if p.suffix.lower() not in (".jpg", ".jpeg"):
        raise ValueError("Format incorrecte.")


    try:
        with PIL.Image.open(p) as img:
            rgb_img = img.convert("RGB")
            arr = np.array(rgb_img)
    except (OSError, PIL.UnidentifiedImageError) as exc:
        raise ValueError(f"Impossible de charger l'image: {exc}")

    print(f"The shape of image is: {arr.shape}")

    return arr