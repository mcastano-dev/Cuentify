from dataclasses import dataclass
from typing import Optional

@dataclass
class Inspeccion:
    inspeccion_id: Optional[int] = None
    extintor_id: int = 0
    fecha: str = ""
    resultado: str = ""
    observaciones: Optional[str] = None

    def __post_init__(self):
        if self.extintor_id <= 0:
            raise ValueError("Extintor ID must be positive")
        if not self.fecha:
            raise ValueError("Fecha is required")
        if not self.resultado:
            raise ValueError("Resultado is required")