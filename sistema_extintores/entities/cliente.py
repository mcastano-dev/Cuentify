from dataclasses import dataclass
from typing import Optional

@dataclass
class Cliente:
    ruc: str
    nombre: str
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None

    def __post_init__(self):
        if not self.ruc:
            raise ValueError("RUC is required")
        if not self.nombre:
            raise ValueError("Nombre is required")