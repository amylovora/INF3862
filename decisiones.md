# Registro de decisiones

| Fecha | Decisión | Alternativas | Justificación | Entrega |
|---|---|---|---|---|
| 2026-11-18 | Dashboard de actividad física y recetas | Modelo predictivo | Objetivo descriptivo alineado con las fuentes | E1 |
| 2026-12-04 | Destinatario: usuarios con reloj; consulta diaria | Dashboard genérico | Se aclara para quién es y qué decisión apoya, corrigiendo observación de E1 | E2 |
| 2026-12-04 | ETL batch diario, no streaming | ELT / tiempo real | Actualización diaria tolera sincronización atrasada y permite validar antes de publicar | E2 |
| 2026-12-04 | Bronze originales; Silver y Gold Parquet | Warehouse y Lakehouse | Data Lake simple suficiente para prototipo; Parquet permite consultas columnares, sin infraestructura transaccional adicional | E2 |
| 2026-12-04 | Gold: una fila por AuthorId y fecha UTC | Medición individual | Granularidad definida según consultas del dashboard | E2 |
| 2026-12-04 | Homologación de dos esquemas de reloj | Un esquema por fabricante | Pulso S y FitBand 2 tienen campos y marcas de tiempo diferentes | E2 |
| 2026-12-04 | Idempotencia por regeneración completa de la muestra | Append sin control | Reejecuciones evitan duplicados; se conserva fecha original del evento | E2 |
| 2026-12-04 | Procesamiento local | Spark | Medir primero la muestra; escalar al superar recursos y ventana diaria | E2 |
