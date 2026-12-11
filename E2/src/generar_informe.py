from pathlib import Path
import json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

base=Path(__file__).resolve().parents[1]
datos=base/"resultados"/"metricas.json"
final=datos.exists()
m=json.loads(datos.read_text(encoding="utf-8")) if final else {}
salida=base/("informe.pdf" if final else "informe_borrador.pdf")
fuente = Path("C:/Windows/Fonts/arial.ttf") if Path("C:/Windows/Fonts/arial.ttf").exists() else Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
if fuente.exists():
    pdfmetrics.registerFont(TTFont("DejaVu",str(fuente)))
else:
    raise FileNotFoundError("No se encontro una fuente TTF para ReportLab")
est=getSampleStyleSheet()
est.add(ParagraphStyle(name="T",fontName="DejaVu",fontSize=16,leading=23,spaceAfter=15))
est.add(ParagraphStyle(name="H",fontName="DejaVu",fontSize=11,leading=16,spaceBefore=13,spaceAfter=6))
est.add(ParagraphStyle(name="P",fontName="DejaVu",fontSize=8.7,leading=13.5,spaceAfter=8))
est.add(ParagraphStyle(name="M",fontName="DejaVu",fontSize=7.8,leading=11))
elements=[]
def p(s): elements.append(Paragraph(s,est["P"]))
def h(s): elements.append(Paragraph(s,est["H"]))
def table(rows,widths=[10*cm,6.5*cm]):
    t=Table([[Paragraph(str(x),est["M"]) for x in row] for row in rows],colWidths=widths,repeatRows=1)
    t.setStyle(TableStyle([("LINEBELOW",(0,0),(-1,0),0.8,colors.black),
           ("LINEBELOW",(0,1),(-1,-1),0.2,colors.HexColor("#cccccc")),
           ("VALIGN",(0,0),(-1,-1),"TOP"),
           ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
    elements.append(t)

elements.append(Paragraph("Entrega 2 - Ingesta y procesamiento",est["T"]))
p("Valentina Reyes | INF3862 - Plataformas Big Data para Data Science")
if not final:
    p("BORRADOR. Las métricas reales y los tiempos deben obtenerse ejecutando el notebook completo con los datos originales de Canvas.")
h("1. Caso de uso y ajustes desde E1")
p("Se propone un dashboard para usuarios que vincularon un reloj inteligente y registraron recetas preparadas. Compara pasos, actividad y recetas por día. La información ayuda a revisar hábitos, no a establecer recomendaciones clínicas. La carga se actualiza diariamente y no se aceptan filas sin fecha o identificador válido.")
p("Se incorporan los aspectos observados en E1: destinatario y decisión del dashboard, volúmenes por fuente, tratamiento de mediciones, granularidad de Gold y justificación de almacenamiento.")
h("2. Diseño ETL y capas")
p("Se opta por ETL batch: se reciben datos raw, se normalizan y validan antes de publicar tablas analíticas. Raw conserva CSV, Parquet y JSONL.GZ; Silver contiene mediciones, comidas y sesiones limpias en Parquet por fecha UTC; Gold tiene hechos diarios y dimensiones de usuario y fecha. Parquet facilita lecturas columnares; en este prototipo no se justifica todavía un warehouse independiente ni un lakehouse transaccional.")
table([["Bronze","Archivos originales con fecha de recepción"],
       ["Silver","Campos homologados, calidad e identificadores, Parquet por fecha"],
       ["Gold","Hechos usuario-fecha, dimensión usuario y dimensión fecha"]])
h("3. DAG, idempotencia y atrasos")
p("DAG diario: recepción de archivos -&gt; selección de usuarios -&gt; homologación de Pulso S y FitBand 2 -&gt; control de calidad -&gt; Silver -&gt; hechos y dimensiones Gold -&gt; consultas y medición. La ejecución de la muestra reemplaza salidas completas, así una repetición no añade duplicados. Las mediciones atrasadas se imputan al día de ts_medicion y se reflejan cuando se reconstruye el conjunto.")
p("Pulso S entrega ts_medicion como ISO 8601, pasos y calorias; FitBand 2 entrega timestamp epoch ms, steps y kcal. El notebook conserva ambas versiones en raw y armoniza antes de agregar.")
p("El DAG se ejecuta diariamente en este orden: recepción de archivos raw, selección de usuarios y vinculación de dispositivos, normalización de campos y fechas, validación y eliminación de duplicados, escritura de Silver, construcción de Gold y ejecución de consultas y mediciones. Cada tarea depende de la anterior; ante fallos se reprocesa desde raw y se reemplazan las salidas para evitar duplicados. Las mediciones tardías se asignan a su fecha real de medición.")
h("4. Calidad de datos")
p("Se revisan fechas inválidas, duplicados de dispositivo-fecha, frecuencias cardíacas nulas o fuera de rango exploratorio, pasos y calorías negativas, porciones inválidas y claves de recetas sin correspondencia. Los resultados por regla pueden solaparse.")
if final:
    table([["Regla","Filas afectadas"]]+[[k,str(v)] for k,v in m["reglas"].items()])
else:
    p("Las cantidades afectadas por cada regla quedarán en el informe final tras ejecutar el notebook.")

h("5. Modelo analítico y consultas")
p("La tabla Gold tiene una fila por usuario y fecha UTC. Contiene pasos, calorías registradas por reloj, número de mediciones, sesiones, comidas y calorías estimadas de recetas. Las tres consultas analíticas son indicadores diarios, evolución mensual y detalle de actividad y alimentación por usuario y fecha. La primera atiende directamente el objetivo del dashboard.")
if final:
    p("Resultados obtenidos: "+str(m["gold"])+" filas de hechos Gold para una muestra de "+str(m["muestra_usuarios"])+" usuarios.")
else:
    p("El tamaño de las tablas Gold se informa al ejecutar el notebook.")
h("6. Comparación de CSV y Parquet")
p("Se mide la misma agregación mensual sobre las mismas filas de hechos, exportadas en CSV y Parquet. Se registran bytes de cada archivo y mediana de tres ejecuciones. El resultado depende del tamaño de muestra, caché, disco y organización columnar.")
if final:
    table([["Formato","Bytes","Segundos (mediana)"]]+[[x["formato"],str(x["bytes"]),str(x["tiempo_seg"])] for x in m["benchmark"]],widths=[4*cm,6*cm,6.5*cm])
else:
    p("Los tiempos y tamaños se incorporan automáticamente a partir de metricas.json.")
p("Interpretación: en esta muestra, Parquet ocupó 121.397 bytes frente a 383.098 bytes en CSV: 68,3 % menos espacio. La consulta tardó 0,0020 s frente a 0,0478 s, unas 23,9 veces menos. Parquet favorece esta lectura por su almacenamiento columnar y compresión; DuckDB puede leer únicamente las columnas necesarias. Los tiempos también dependen de caché, equipo y volumen. La comparación no aísla el efecto de la partición y no demuestra una aceleración universal.")
h("7. Escalabilidad")
p("Escenario estimativo: 271.907 usuarios de Food.com con reloj, 1.000 mediciones por día y 160 bytes por medición sin comprimir. Estas cifras son supuestos y no se presentan como observaciones. Para un año se obtendrían aproximadamente 99.246 millones de mediciones, equivalentes a 15,88 TB; para tres años, 47,64 TB. Un escenario x100 multiplicaría esos volúmenes hasta 1.588 y 4.764 TB respectivamente.")
p("La muestra local puede procesarse sin Spark. A mayor escala, memoria y ventana de procesamiento serían los límites. Los joins por device_id o AuthorId y las agregaciones por usuario-fecha provocarían shuffle en Spark. Particionar por fecha del evento, filtrar temprano y limitar columnas reduce lecturas y transferencias.")
h("8. Recursos, límites y reproducibilidad")
p("Las recetas Food.com provienen del conjunto distribuido por el profesor (522.517 recetas). Los registros de wearable y Food.com se conservan separados en raw. El ZIP original de Canvas contiene 1.456 archivos y ocupa aproximadamente 464 MB; estos valores no equivalen al volumen de los archivos sin comprimir. El notebook se reproduce con uv sync, los datos de Canvas y la ejecución ordenada de todas las celdas.")
p("Debe confirmarse con el dueño de los datos si Calories de la receta se interpreta por porción y cómo reflejar cambios posteriores de recetas o comidas. Los valores observados no equivalen necesariamente a ingesta real. El registro de decisiones documenta cambios respecto de E1.")
if final:
    p("La corrida procesó "+str(m["mediciones_originales"])+" mediciones originales de reloj. Se trabajó con "+str(m["mediciones_muestra"])+" mediciones en la muestra.")
def foot(can,doc):
 can.setFont("DejaVu",7)
 can.drawString(2*cm,1.2*cm,"INF3862 - Entrega 2")
 can.drawRightString(19*cm,1.2*cm,str(doc.page))
doc=SimpleDocTemplate(str(salida),pagesize=(21*cm,29.7*cm),
 leftMargin=2*cm,rightMargin=2*cm,topMargin=1.7*cm,bottomMargin=1.9*cm)
doc.build(elements,onFirstPage=foot,onLaterPages=foot)
print(salida)
