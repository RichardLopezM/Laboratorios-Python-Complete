import random
import time
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def reintentar_con_backoff(
    max_intentos: int = 3,
    espera_inicial: float = 0.5,
    factor_backoff: float = 2.0,
    excepciones: tuple[type[Exception], ...] = (Exception,),
    usar_jitter: bool = True,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Reintenta una función fallida aplicando espera exponencial entre intentos."""

    def decorador(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def envoltura(*args: P.args, **kwargs: P.kwargs) -> R:
            espera_actual = espera_inicial

            for intento in range(1, max_intentos + 1):
                try:
                    return func(*args, **kwargs)
                except excepciones as error:
                    if intento == max_intentos:
                        print(
                            f"[Fallo definitivo] '{func.__name__}' agotó {max_intentos} intentos."
                        )
                        raise

                    variacion = (
                        random.uniform(0, 0.2 * espera_actual) if usar_jitter else 0.0
                    )
                    tiempo_pausa = espera_actual + variacion

                    print(
                        f"[Intento {intento}/{max_intentos}] Error en '{func.__name__}': {error}. "
                        f"Reintentando en {tiempo_pausa:.2f}s..."
                    )
                    time.sleep(tiempo_pausa)
                    espera_actual *= factor_backoff

            raise RuntimeError("Flujo inesperado al agotar reintentos.")

        return envoltura

    return decorador
