import numpy as np

def give_bmi(height: list[int | float], weight: list[int | float]) -> list[int | float]:
    if type(height) is not list and type(weight) is not list:
        raise TypeError("Type invalide")
    if len(height) != len(weight):
        raise ValueError("Valeur incorrecte")

    for h, w in zip(height, weight):
        h_ok = (type(h) is int or type(h) is float) and h>0
        w_ok = (type(w) is int or type(w) is float) and w>0
        if not h_ok or not w_ok:
            raise TypeError("Type ou valeur invalide")
    h_arr = np.array(height)
    w_arr = np.array(weight)
    bmi = w_arr / (h_arr ** 2)
    return  bmi.tolist()


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    if type(bmi) is not list or type(limit) is not int:
        raise TypeError("Type invalide")

    for x in bmi:
        if type(x) is not int and type(x) is not float:
            raise TypeError("Type invalide")

    bmi_arr = np.array(bmi)
    result = bmi_arr > limit
    return [bool(v) for v in result]