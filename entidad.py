from dataclasses import dataclass, field
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal


@dataclass(order=True)
class Order:
    """Entidad de dominio que representa una orden con cálculos derivados y comparación por total."""

    # Campos usados para ordenar y comparar instancias (order=True)
    total: Decimal = field(init=False)
    id_orden: int

    # Campos de datos (compare=False evita que interfieran en la comparación < o >)
    cliente: str = field(compare=False)
    cantidad: int = field(compare=False)
    precio_unitario: Decimal = field(compare=False)
    tasa_impuesto: Decimal = field(default=Decimal("0.16"), compare=False)
    creada_en: datetime = field(default_factory=datetime.now, compare=False)

    # Otros campos calculados automáticamente
    subtotal: Decimal = field(init=False, compare=False)
    impuesto: Decimal = field(init=False, compare=False)

    def __post_init__(self) -> None:
        if self.cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0.")
        if self.precio_unitario < Decimal("0"):
            raise ValueError("El precio unitario no puede ser negativo.")

        # Cálculos derivados con redondeo financiero a 2 decimales
        self.subtotal = (self.precio_unitario * self.cantidad).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        self.impuesto = (self.subtotal * self.tasa_impuesto).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        self.total = (self.subtotal + self.impuesto).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
