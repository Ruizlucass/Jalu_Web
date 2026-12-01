from docx import Document
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

path=Path(r"C:\Users\tesei\Desktop\Jalu_Web\Carpeta_TFI_JALU_Personalizada.docx")
doc=Document(path)

def set_text(p, value):
    if p.runs:
        p.runs[0].text=value
        for r in p.runs[1:]: r.text=""
    else: p.add_run(value)

# Cite the supplied guide and distinguish it from the FLUXX project facts.
for p in doc.paragraphs:
    if p.text.startswith("Criterio de lectura:"):
        set_text(p, p.text + " La estructura de los capítulos sigue la guía de presentación PPS-TFI (Universidad Tecnológica Nacional, Facultad Regional Tucumán, 2025); FLUXX se usa únicamente como referencia formal (Acosta et al., s. f.).")

# Add a date field to each milestone without inventing calendar dates.
milestones=next(t for t in doc.tables if len(t.rows)>=5 and t.rows[0].cells[0].text=="Hito" and t.rows[0].cells[1].text=="Entregable verificable")
milestones.add_column(Inches(1.15))
set_text(milestones.rows[0].cells[2].paragraphs[0], "Fecha prevista")
for row in milestones.rows[1:]:
    set_text(row.cells[2].paragraphs[0], "[A acordar]")
    for r in row.cells[2].paragraphs[0].runs:
        r.font.size=Pt(8)
for row in milestones.rows:
    row.cells[0].width=Inches(2.55)
    row.cells[1].width=Inches(3.15)
    row.cells[2].width=Inches(1.15)

# Keep the APA 7 reference list alphabetized by author.
refhead=next(p for p in doc.paragraphs if p.style.name=="Heading 1" and p.text.startswith("11. Referencias"))
annex=next(p for p in doc.paragraphs if p.style.name=="Heading 1" and p.text.startswith("12. Anexos"))
refs=[]
node=refhead._p.getnext()
while node is not None and node is not annex._p:
    if node.tag==qn("w:p"):
        text="".join(t.text or "" for t in node.iter(qn("w:t")))
        if text.strip(): refs.append(text)
    node=node.getnext()
for p in list(doc.paragraphs):
    if p.text in refs:
        p._element.getparent().remove(p._element)
for text in sorted(refs, key=lambda x:x.casefold()):
    p=annex.insert_paragraph_before(text,style="Normal")
    p.paragraph_format.left_indent=Pt(36)
    p.paragraph_format.first_line_indent=Pt(-36)
    p.paragraph_format.space_after=Pt(7)
    for r in p.runs:r.font.size=Pt(9)

doc.save(path)
print(path)
