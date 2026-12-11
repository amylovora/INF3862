# INF3862 - Proyecto de recetas y wearables

Valentina Reyes

El objetivo es construir un dashboard diario para usuarios de la aplicación que vinculan un wearable y preparan recetas de Food.com. Permite comparar actividad física y recetas preparadas, sin atribuir valor clínico a las estimaciones.

## E1

`entrega1Proyecto.md`


## E2

El notebook se encuentra en `src/entrega2.ipynb`, el informe final en `informe.pdf` y el registro de decisiones en `decisiones.md`.

1. Descargar el archivo `datos_proyecto_INF3862.zip` desde Canvas y guardarlo dentro de `datos/`. El notebook también detecta nombres con `(1)`.
2. Abrir una terminal dentro de la carpeta `E2` y ejecutar `uv sync`. Esto crea el entorno virtual y genera `uv.lock` cuando aún no exista.
3. Abrir `src/entrega2.ipynb` en Jupyter/VS Code con el entorno de `uv`. Ejecutar todas las celdas en orden.
4. Ejecutar `uv run python src/generar_informe.py` para producir el informe definitivo con conteos y tiempos de la muestra.
5. Subir a GitHub la carpeta `E2` con `informe.pdf`, el notebook ejecutado, `uv.lock`, `pyproject.toml`, `decisiones.md`, `README.md`, `datos/README.md` y `src/generar_informe.py`. No subir el ZIP original ni los archivos Parquet generados.

