# clasificador-paquetes

Clasifica paquetes de un CSV como `normal` o `urgente` con un modelo ya entrenado.

## Instalar

```bash
uv sync
```

## Ejecutar

Desde la raiz del proyecto. Lee `data/raw/paquetes.csv`, usa `models/modelo.joblib`
y guarda `resultados.csv`:

```bash
uv run python -m clasificador_paquetes.inference
```

## Probar

```bash
uv run pytest
```