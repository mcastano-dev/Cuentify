from dataclasses import dataclass
from typing import Optional

@dataclass
class Factura:
    factura_id: Optional[int] = None
    ruc: str = ""
    fecha: str = ""
    total: float = 0.0

    def __post_init__(self):
        if not self.ruc:
            raise ValueError("RUC is required")
        if not self.fecha:
            raise ValueError("Fecha is required")
        if self.total < 0:
            raise ValueError("Total must be non-negative")