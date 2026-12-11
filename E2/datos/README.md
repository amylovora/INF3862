# Obtener datos

Descargar desde Canvas `datos_proyecto_INF3862.zip` y dejarlo en la carpeta `datos/` (sin descomprimir). El notebook busca un único ZIP `datos_proyecto_INF3862*.zip`.

Estructura del ZIP del profesor:
- `foodcom/recipes.parquet` (522.517 recetas) y `reviews.parquet` (1.401.982 reseñas).
- `wearable/dispositivos.csv`, `comidas.csv`, `sesiones.jsonl`.
- `wearable/mediciones/AAAA-MM-DD/HH.jsonl.gz` (1.440 lotes).

Pulso S: `device_id`, `ts_medicion`, `ts_recepcion`, `frecuencia_cardiaca`, `pasos`, `calorias`.
FitBand 2: `dev`, `timestamp` (epoch ms), `received_at`, `fc`, `steps`, `kcal`.

Los archivos de entrada no se publican en el repositorio.
La muestra usa hasta 100 usuarios ordenados por AuthorId. El identificador `AuthorId` en recetas corresponde al autor de la receta, no al usuario que la prepara.
