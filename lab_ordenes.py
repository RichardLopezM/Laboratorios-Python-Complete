from pydantic import ValidationError

from entidad import Order
from esquemas import OrderIn, OrderOut


def ejecutar_laboratorio() -> None:
    datos_crudos = [
        {
            "id_orden": 101,
            "cliente": "  ana lópez ",
            "cantidad": 2,
            "precio_unitario": "450.00",
        },
        {
            "id_orden": 102,
            "cliente": "carlos ruiz",
            "cantidad": 5,
            "precio_unitario": "120.50",
        },
        {
            "id_orden": 103,
            "cliente": "sofía díaz",
            "cantidad": 1,
            "precio_unitario": "950.00",
        },
        # Registro inválido para probar la captura de Pydantic
        {"id_orden": -5, "cliente": "x", "cantidad": 0, "precio_unitario": "-10"},
    ]

    entidades: list[Order] = []

    print("=== 1. Validación (OrderIn) y conversión a Entidad (Order) ===")
    for registro in datos_crudos:
        try:
            entrada = OrderIn.model_validate(registro)
            orden = entrada.to_entity()
            entidades.append(orden)
            print(f"[OK] Orden #{orden.id_orden} -> Total calculado: ${orden.total}")
        except ValidationError as err:
            print(
                f"[Error de validación] Registro rechazado ({err.error_count()} errores):"
            )
            for detalle in err.errors():
                print(f"   - Campo '{detalle['loc'][0]}': {detalle['msg']}")

    print("\n=== 2. Comparaciones y ordenamiento entre entidades Order ===")
    orden_a, orden_b = entidades[0], entidades[1]
    print(
        f"¿Orden #{orden_a.id_orden} (${orden_a.total}) > Orden #{orden_b.id_orden} (${orden_b.total})?: {orden_a > orden_b}"
    )
    print(
        f"Orden más alta (max): #{max(entidades).id_orden} con ${max(entidades).total}"
    )
    print(
        f"Orden más baja (min): #{min(entidades).id_orden} con ${min(entidades).total}"
    )

    print("\n=== 3. Ordenamiento ascendente y serialización a OrderOut (JSON) ===")
    for orden in sorted(entidades):
        salida = OrderOut.from_entity(orden)
        print(salida.model_dump_json(indent=2))


if __name__ == "__main__":
    ejecutar_laboratorio()
