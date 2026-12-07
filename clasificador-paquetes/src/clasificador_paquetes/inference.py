import csv
from pathlib import Path
import joblib
from .contracts import Entrada, Salida

COLUMNAS_SALIDA = ["id_paquete", "categoria", "confianza"]

def leer_csv(ruta: Path) -> list[Entrada]:
    with open(ruta, encoding="utf-8", newline="") as archivo:
        entradas = [Entrada.model_validate(fila) for fila in csv.DictReader(archivo)]
    if not entradas:
        raise ValueError(f"El CSV {ruta} no tiene filas de datos")
    return entradas


def preprocesar(entrada: Entrada) -> list[float]:
    return [round(entrada.peso_kg, 1), float(entrada.distancia_km)]


def cargar_modelo(ruta: Path):
    return joblib.load(ruta)


def predecir(entrada: Entrada, modelo) -> Salida:
    matriz = [preprocesar(entrada)]
    categoria = modelo.predict(matriz)[0]
    confianza = max(modelo.predict_proba(matriz)[0])
    return Salida(
        id_paquete=entrada.id_paquete,
        categoria=str(categoria),
        confianza=float(confianza),
    )


def guardar_csv(resultados: list[Salida], ruta: Path) -> None:
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=COLUMNAS_SALIDA)
        escritor.writeheader()
        for resultado in resultados:
            escritor.writerow(resultado.model_dump())


def ejecutar(entrada: Path, modelo: Path, salida: Path) -> None:
    entradas = leer_csv(entrada)
    modelo_cargado = cargar_modelo(modelo)
    resultados = [predecir(paquete, modelo_cargado) for paquete in entradas]
    guardar_csv(resultados, salida)


if __name__ == "__main__":
    ejecutar(
        Path("data/raw/paquetes.csv"),
        Path("models/modelo.joblib"),
        Path("resultados.csv"),
    )
