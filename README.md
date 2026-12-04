# INF3862 - Proyecto de recetas y wearables

Valentina Reyes

El objetivo es construir un dashboard diario para usuarios de la aplicación que vinculan un wearable y preparan recetas de Food.com. Permite comparar actividad física y recetas preparadas, sin atribuir valor clínico a las estimaciones.

## E2

El notebook se encuentra en `entregas/E2/src/entrega2.ipynb`, el informe final debe quedar en `entregas/E2/informe.pdf` y el registro de decisiones en `decisiones.md`.

1. Descargar el archivo `datos_proyecto_INF3862.zip` desde Canvas y guardarlo dentro de `datos/`. El notebook también detecta nombres con `(1)`.
2. Ejecutar `uv sync` desde la raíz del repositorio. Esto genera el archivo `uv.lock`, que debe subirse a GitHub.
3. Abrir `entregas/E2/src/entrega2.ipynb` en Jupyter/VS Code con el entorno de `uv`. Ejecutar todas las celdas.
4. Ejecutar `uv run python entregas/E2/src/generar_informe.py` para producir el informe definitivo con conteos y tiempos de la muestra.
5. Subir a GitHub `entregas/E2/informe.pdf`, el notebook ejecutado, `uv.lock`, `pyproject.toml`, `decisiones.md` y los README. No subir el ZIP original ni Parquet generados.

## Estado del trabajo

El notebook incluido ya se ejecutó con la muestra de 100 usuarios y conserva sus salidas. El PDF incluido es la versión final, con métricas reales y el DAG descrito en texto. Para reproducirlo, colocar nuevamente el ZIP de Canvas en `datos/`, ejecutar `uv sync` y luego las celdas en orden. Para regenerar el informe desde cero, ejecutar antes el notebook para crear `entregas/E2/resultados/metricas.json`.
