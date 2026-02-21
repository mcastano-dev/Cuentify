from dataclasses import dataclass
from typing import Optional

@dataclass
class ClientePrecio:
    cliente_precio_id: Optional[int] = None
    ruc: str = ""
    producto_id: int = 0
    precio_especial: float = 0.0

    def __post_init__(self):
        if not self.ruc:
            raise ValueError("RUC is required")
        if self.producto_id <= 0:
            raise ValueError("Producto ID must be positive")
        if self.precio_especial < 0:
            raise ValueError("Precio especial must be non-negative")