from dataclasses import dataclass
from typing import Optional

@dataclass
class Extintor:
    extintor_id: Optional[int] = None
    ruc: str = ""
    codigo: str = ""
    marca: str = ""
    tipo: str = ""
    ultima_recarga: Optional[str] = None
    proxima_recarga: Optional[str] = None
    vida_util_cumplida: bool = False

    def __post_init__(self):
        if not self.ruc:
            raise ValueError("RUC is required")
        if not self.codigo:
            raise ValueError("Codigo is required")