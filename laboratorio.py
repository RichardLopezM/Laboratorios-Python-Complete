import random
import time

from reintentos import reintentar_con_backoff
from utilidades import dividir_en_lotes, temporizador


@reintentar_con_backoff(
    max_intentos=4,
    espera_inicial=0.3,
    factor_backoff=2.0,
    excepciones=(ConnectionError,),
)
def enviar_lote_a_servidor(numero_lote: int, registros: list[int]) -> str:
    """Simula el envío de un lote con un 60 % de probabilidad de fallo transitorio."""
    time.sleep(0.1)  # Simula latencia de red
    if random.random() < 0.6:
        raise ConnectionError(f"Tiempo de espera agotado al enviar lote #{numero_lote}")
    return f"Lote #{numero_lote} procesado ({len(registros)} registros)"


def ejecutar_laboratorio() -> None:
    # Simulamos 23 registros que procesaremos en lotes de 5
    datos_entrada = range(1, 24)

    with temporizador("Procesamiento completo del laboratorio") as metricas_globales:
        for indice_lote, lote in enumerate(
            dividir_en_lotes(datos_entrada, tamano_lote=5), start=1
        ):
            print(f"\n--- Procesando Lote #{indice_lote}: {lote} ---")
            with temporizador(f"Lote #{indice_lote}"):
                try:
                    resultado = enviar_lote_a_servidor(indice_lote, lote)
                    print(f"[OK] {resultado}")
                except ConnectionError:
                    print(
                        f"[ALERTA] No se pudo completar el Lote #{indice_lote} tras reintentos."
                    )

    print(
        f"\nResumen: tiempo total registrado = {metricas_globales['duracion_segundos']:.4f}s"
    )


if __name__ == "__main__":
    ejecutar_laboratorio()
