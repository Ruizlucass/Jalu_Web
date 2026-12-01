from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
from pathlib import Path
from copy import deepcopy

path = Path(r"C:\Users\tesei\Desktop\Jalu_Web\Carpeta_TFI_JALU_Personalizada.docx")
doc = Document(path)

def set_text(paragraph, text):
    if paragraph.runs:
        paragraph.runs[0].text = text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(text)

# Cover: follow the UTN-FRT guide and identify the linked enterprise.
for para in doc.paragraphs:
    if para.text.startswith("FACULTAD REGIONAL"):
        set_text(para, "FACULTAD REGIONAL TUCUMÁN")
    if para.text == "TRABAJO FINAL INTEGRADOR":
        set_text(para, "PROYECTO PPS-TFI  |  TRABAJO FINAL INTEGRADOR")
    if para.text.startswith("Carpeta de trabajo basada"):
        set_text(para, "Tucumán, Argentina  |  2026")

cover = doc.tables[0]
cover_rows = [
    ("Institución / empresa vinculante", "Universidad Tecnológica Nacional - Facultad Regional Tucumán / JALU"),
    ("Fecha de presentación", "Tucumán, Argentina, [completar fecha acordada]"),
]
for left, right in cover_rows:
    row = cover.add_row()
    set_text(row.cells[0].paragraphs[0], left)
    set_text(row.cells[1].paragraphs[0], right)
    for i, cell in enumerate(row.cells):
        cell.vertical_alignment = 1
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), "F4F5F6" if len(cover.rows) % 2 == 0 else "FFFFFF")
        tcPr.append(shd)
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.name = "Aptos"
                run.font.size = Pt(8.25)
                run.font.color.rgb = RGBColor.from_string("202124")
    row.cells[0].width = cover.rows[0].cells[0].width
    row.cells[1].width = cover.rows[0].cells[1].width

# Replace the hand-written table of contents with a Word TOC field that
# populates page numbers from the actual pagination when opened/updated.
paras = doc.paragraphs
index_pos = next(i for i, p in enumerate(paras) if p.text == "2. ÍNDICE")
first_item = paras[index_pos + 1]
set_text(first_item, "")
p = first_item
r = p.add_run()
begin = OxmlElement("w:fldChar"); begin.set(qn("w:fldCharType"), "begin"); r._r.append(begin)
instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = ' TOC \\o "1-2" \\h \\z \\u '; r._r.append(instr)
sep = OxmlElement("w:fldChar"); sep.set(qn("w:fldCharType"), "separate"); r._r.append(sep)
text = OxmlElement("w:t"); text.text = "Índice automático: actualizar campos en Word para mostrar la paginación."; r._r.append(text)
end = OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"), "end"); r._r.append(end)
for item in list(doc.paragraphs[index_pos + 2:]):
    if item.style.name.startswith("Heading"):
        break
    item._element.getparent().remove(item._element)

# Documented comparison of current restaurant ordering alternatives.
comparison = next(t for t in doc.tables if len(t.rows) >= 4 and "Alternativa" in t.rows[0].cells[0].text)
replacement = [
    ["Alternativa", "Funciones descritas por la fuente", "Comparación con JALU"],
    ["Atención directa por mensajería", "El negocio recibe consultas y coordina pedidos en conversación. Este flujo general debe validarse con JALU; no se atribuye como su proceso actual.", "Es simple para consultas, pero el historial y la actualización del menú pueden quedar repartidos entre conversaciones."],
    ["PedidosYa", "La propuesta para comercios incluye presencia en la app, portal de autogestión para cambiar productos y precios, consultar estadísticas y gestionar promociones; aplica un esquema comercial por comisión (PedidosYa, s. f.).", "Aporta descubrimiento de clientes y herramientas de operación/entrega de la plataforma. JALU ofrece una experiencia y reglas propias en su sitio; no reemplaza el alcance de una red externa."],
    ["Rappi Partners", "El portal permite gestionar menú, fotos, descripciones, promociones y ventas; Rappi distingue el portal de gestión del sistema para recibir órdenes y ofrece logística según el servicio contratado (Rappi, s. f.).", "Ofrece gestión y alcance de marketplace. JALU reúne marca, reservas y pedidos en su canal; la operación de reparto debe resolverse según el modelo propio."],
    ["Sitio propio de JALU", "El repositorio contiene menú, solicitudes de pedidos y reservas, promociones y paneles con roles.", "Permite controlar presentación, reglas de reservas y recorrido de cliente. Requiere mantener el sitio, la infraestructura y la difusión del canal."],
]
for i, vals in enumerate(replacement):
    if i < len(comparison.rows):
        row = comparison.rows[i]
    else:
        row = comparison.add_row()
    for j, val in enumerate(vals):
        cell = row.cells[j]
        set_text(cell.paragraphs[0], val)
        if i == 0:
            shd = OxmlElement("w:shd"); shd.set(qn("w:fill"), "B5121B"); cell._tc.get_or_add_tcPr().append(shd)
            for run in cell.paragraphs[0].runs:
                run.bold = True; run.font.color.rgb = RGBColor(255,255,255)
        else:
            for run in cell.paragraphs[0].runs:
                run.font.size = Pt(8.25)
    for cell, width in zip(row.cells, (1.35, 2.9, 2.6)):
        cell.width = __import__("docx").shared.Inches(width)

# Add in-text citations to the technical overview and the security rationale.
for para in doc.paragraphs:
    if para.text.startswith("Una aplicación web permite publicar funcionalidades"):
        set_text(para, para.text + " La documentación de React y Vite describe estos modelos de componentes y compilación (React, s. f.; Vite, s. f.).")
    elif para.text.startswith("React organiza la interfaz en componentes;"):
        set_text(para, para.text + " Supabase documenta el uso de Auth con PostgreSQL para la gestión de sesiones (Supabase, s. f.-a).")
    elif para.text.startswith("Supabase Auth gestiona la sesión."):
        set_text(para, para.text + " La documentación de Supabase indica que RLS debe configurarse junto con los permisos para las tablas expuestas (Supabase, s. f.-b).")
    elif para.text.startswith("La combinación React, Vite y Supabase brinda"):
        set_text(para, para.text + " (React, s. f.; Supabase, s. f.-a, s. f.-b; Vite, s. f.).")

# Make the calendar explicitly weekly and surface the date fields still to be agreed.
gantt = next(t for t in doc.tables if len(t.rows) >= 8 and "Bloque inicial" in t.rows[0].cells[1].text)
for cell, value in zip(gantt.rows[0].cells, ["Etapa", "Semana 1", "Semana 2", "Semana 3", "Semana 4 / hito"]):
    set_text(cell.paragraphs[0], value)
for para in doc.paragraphs:
    if para.text.startswith("Los bloques expresan orden y solapamiento"):
        set_text(para, "Las semanas expresan una secuencia estimada, no fechas ya acordadas. Completar fecha de inicio, revisiones con el tutor y fecha de presentación en el cronograma definitivo.")

# References in APA 7 style, including the sources cited in the comparison.
ref_heading = next(p for p in doc.paragraphs if p.style.name == "Heading 1" and p.text.startswith("11. Referencias"))
annex_heading = next(p for p in doc.paragraphs if p.style.name == "Heading 1" and p.text.startswith("12. Anexos"))
node = ref_heading._p.getnext()
while node is not None and node is not annex_heading._p:
    following = node.getnext()
    node.getparent().remove(node)
    node = following
references = [
    "Acosta, R., Medina, A., & Tolaba, G. (s. f.). Carpeta TFI - FLUXX [Documento modelo proporcionado].",
    "PedidosYa. (s. f.). Registra tu negocio en Argentina. Recuperado el 25 de noviembre de 2026, de https://socios.pedidosya.com.ar/es?language=es",
    "PostgreSQL Global Development Group. (s. f.). PostgreSQL documentation. Recuperado el 25 de noviembre de 2026, de https://www.postgresql.org/docs/",
    "Rappi. (s. f.). ¿Cómo vender en Rappi con tu restaurante? Recuperado el 25 de noviembre de 2026, de https://merchants.rappi.com/es-ar/unete-a-rappi",
    "React. (s. f.). Quick start. Recuperado el 25 de noviembre de 2026, de https://react.dev/learn",
    "Supabase. (s. f.-a). Auth. Recuperado el 25 de noviembre de 2026, de https://supabase.com/docs/guides/auth",
    "Supabase. (s. f.-b). Row level security. Recuperado el 25 de noviembre de 2026, de https://supabase.com/docs/guides/database/postgres/row-level-security",
    "Vite. (s. f.). Getting started. Recuperado el 25 de noviembre de 2026, de https://vite.dev/guide/",
    "Universidad Tecnológica Nacional, Facultad Regional Tucumán. (2025). Guía para la carpeta de presentación del proyecto PPS-TFI [Documento institucional proporcionado].",
]
ref_paras = []
for ref in references:
    para = annex_heading.insert_paragraph_before(ref, style="Normal")
    para.paragraph_format.left_indent = Pt(36)
    para.paragraph_format.first_line_indent = Pt(-36)
    para.paragraph_format.space_after = Pt(7)
    for run in para.runs:
        run.font.size = Pt(9)
annex_heading.paragraph_format.page_break_before = True

# Add the source-folder model to the references with an APA-style citation and
# preserve the automatic page number and update-on-open settings.
settings = doc.settings._element
update = OxmlElement("w:updateFields"); update.set(qn("w:val"), "true"); settings.append(update)
doc.core_properties.title = "Carpeta TFI JALU"
doc.core_properties.subject = "Presentación del proyecto PPS-TFI"
doc.save(path)
print(path)
