import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    if type(family) is not list:
        raise TypeError("Type non valide: family doit être une liste.")
    if len(family) == 0:
        raise ValueError("Valeur incorrecte: la liste est vide")
    if type(start) is not int or type(end) is not int:
        raise TypeError("Type non valide: start et end doivent être des entiers.")

    expected_len = len(family[0]) if type(family[0]) is list else None
    if expected_len is None or expected_len == 0:
        raise ValueError("Valeur incorrecte: chaque ligne doit être une liste non vide.")

    for row in family:
        if type(row) is not list:
            raise TypeError("Type non valide : chaque ligne doit être une liste")
        if len(row) != expected_len:
            raise ValueError("Valeur incorrecte: toutes les lignes doivent avoir la même taille.")

    arr = np.array(family)
    if arr.ndim != 2:
        raise ValueError("Valeur incorrecte: l'entrée doit être un tableau 2D.")

    print(f"My shape is : {arr.shape}")
    sliced = arr[start:end]
    print(f"My new shape is : {sliced.shape}")
    return sliced.tolist()