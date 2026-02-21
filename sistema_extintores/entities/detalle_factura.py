from dataclasses import dataclass
from typing import Optional

@dataclass
class DetalleFactura:
    detalle_id: Optional[int] = None
    factura_id: int = 0
    cliente_precio_id: int = 0
    cantidad: int = 0
    subtotal: float = 0.0

    def __post_init__(self):
        if self.factura_id <= 0:
            raise ValueError("Factura ID must be positive")
        if self.cliente_precio_id <= 0:
            raise ValueError("Cliente Precio ID must be positive")
        if self.cantidad <= 0:
            raise ValueError("Cantidad must be positive")
        if self.subtotal < 0:
            raise ValueError("Subtotal must be non-negative")