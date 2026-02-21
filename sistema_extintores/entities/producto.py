from dataclasses import dataclass
from typing import Optional

@dataclass
class Producto:
    producto_id: Optional[int] = None
    descripcion: str = ""
    precio_base: float = 0.0

    def __post_init__(self):
        if not self.descripcion:
            raise ValueError("Descripcion is required")
        if self.precio_base < 0:
            raise ValueError("Precio base must be non-negative")