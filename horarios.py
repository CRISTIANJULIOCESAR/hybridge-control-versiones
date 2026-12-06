from dataclasses import dataclass
from datetime import time


@dataclass(frozen=True)
class Clase:
    aula: str
    inicio: time
    fin: time

    def __post_init__(self):
        if self.inicio >= self.fin:
            raise ValueError("La clase debe terminar después de empezar.")


def hay_traslape(primera: Clase, segunda: Clase) -> bool:
    """Compara clases del mismo día con intervalos [inicio, fin)."""
    return (
        primera.aula == segunda.aula
        and primera.inicio < segunda.fin
        and segunda.inicio < primera.fin
    )
