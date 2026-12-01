from docx import Document
from pathlib import Path
from docx.shared import Pt
from docx.shared import RGBColor

path=Path(r"C:\Users\tesei\Desktop\Jalu_Web\Carpeta_TFI_JALU_Personalizada.docx")
doc=Document(path)

def set_text(paragraph, text):
    if paragraph.runs:
        paragraph.runs[0].text=text
        for r in paragraph.runs[1:]: r.text=""
    else: paragraph.add_run(text)

cover=doc.tables[0]
set_text(cover.rows[1].cells[0].paragraphs[0], "Autores/as")
set_text(cover.rows[1].cells[1].paragraphs[0], "Lucas Benjamin Teseira (Legajo 59052)\nLucas Benjamin Ruiz (Legajo 59048)")
set_text(cover.rows[2].cells[1].paragraphs[0], "Ing. Raúl Prado")
for cell in cover.rows[1].cells:
    for p in cell.paragraphs:
        for r in p.runs:r.font.size=Pt(8.25)

for p in doc.paragraphs:
    if p.text.startswith("La propuesta se organiza en etapas con entregables verificables"):
        set_text(p, "La propuesta se organiza en etapas con entregables verificables y una dedicación referencial total de 95 horas para el alcance de JALU. La guía PPS-TFI no fija una cantidad de horas; este cálculo es una estimación preliminar para revisar con el tutor, no un registro de horas realizadas. Las fechas deben acordarse con el tutor.")
    if p.text.startswith("La distribución de horas es estimativa"):
        set_text(p, "La guía PPS-TFI no prescribe un total de horas ni un valor monetario. El presupuesto monetario queda pendiente hasta acordar el valor hora y la moneda con el tutor o la cátedra. La distribución de horas es estimativa, no una certificación de trabajo completado.")

# APA 7 formats standalone webpage/document titles in italics.
for p in doc.paragraphs:
    if p.paragraph_format.left_indent and p.text and ". (s. f" in p.text or ". (2025)." in p.text:
        text=p.text
        marker="). "
        pos=text.find(marker)
        if pos < 0: continue
        title_start=pos+len(marker)
        title_end=text.find(" Recuperado", title_start)
        if title_end < 0:
            title_end=text.find(" [", title_start)
        if title_end < 0: title_end=len(text)
        prefix=text[:title_start]
        title=text[title_start:title_end]
        suffix=text[title_end:]
        for run in list(p.runs): p._p.remove(run._r)
        p.add_run(prefix)
        italic=p.add_run(title); italic.italic=True
        p.add_run(suffix)
        for run in p.runs: run.font.size=Pt(9)

doc.save(path)
print(path)
