import time
from collections.abc import Generator, Iterable, Iterator
from contextlib import contextmanager
from itertools import islice
from typing import TypeVar

T = TypeVar("T")


def dividir_en_lotes(
    datos: Iterable[T], tamano_lote: int
) -> Generator[list[T], None, None]:
    """Divide cualquier iterable en listas de tamaño máximo 'tamano_lote' bajo demanda."""
    if tamano_lote <= 0:
        raise ValueError("El tamaño del lote debe ser un entero mayor a 0.")

    iterador: Iterator[T] = iter(datos)
    while lote := list(islice(iterador, tamano_lote)):
        yield lote


@contextmanager
def temporizador(
    nombre_bloque: str = "Bloque",
) -> Generator[dict[str, float], None, None]:
    """Mide el tiempo exacto de ejecución de un bloque 'with' en segundos."""
    metricas: dict[str, float] = {"duracion_segundos": 0.0}
    inicio = time.perf_counter()
    try:
        yield metricas
    finally:
        fin = time.perf_counter()
        metricas["duracion_segundos"] = fin - inicio
        print(
            f"[Temporizador] '{nombre_bloque}' finalizó en {metricas['duracion_segundos']:.4f}s"
        )
