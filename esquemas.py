from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from entidad import Order


class OrderIn(BaseModel):
    """Esquema de validación para datos de entrada."""

    model_config = ConfigDict(str_strip_whitespace=True)

    id_orden: int = Field(gt=0, description="Identificador único positivo")
    cliente: str = Field(min_length=2, max_length=100)
    cantidad: int = Field(gt=0)
    precio_unitario: Decimal = Field(ge=Decimal("0.00"))
    tasa_impuesto: Decimal = Field(
        default=Decimal("0.16"), ge=Decimal("0"), le=Decimal("1")
    )

    @field_validator("cliente")
    @classmethod
    def normalizar_cliente(cls, valor: str) -> str:
        return valor.title()

    def to_entity(self) -> Order:
        """Convierte el esquema validado en una entidad de dominio Order."""
        return Order(
            id_orden=self.id_orden,
            cliente=self.cliente,
            cantidad=self.cantidad,
            precio_unitario=self.precio_unitario,
            tasa_impuesto=self.tasa_impuesto,
        )


class OrderOut(BaseModel):
    """Esquema de respuesta con los cálculos derivados de la entidad."""

    id_orden: int
    cliente: str
    cantidad: int
    precio_unitario: Decimal
    subtotal: Decimal
    impuesto: Decimal
    total: Decimal
    creada_en: datetime

    @classmethod
    def from_entity(cls, order: Order) -> "OrderOut":
        """Construye un modelo de salida a partir de una entidad Order."""
        return cls(
            id_orden=order.id_orden,
            cliente=order.cliente,
            cantidad=order.cantidad,
            precio_unitario=order.precio_unitario,
            subtotal=order.subtotal,
            impuesto=order.impuesto,
            total=order.total,
            creada_en=order.creada_en,
        )
