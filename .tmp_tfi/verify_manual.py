from docx import Document
from pathlib import Path
p=Path(r'C:\Users\tesei\Desktop\Jalu_Web\Manual_Usuario_Jalu.docx')
d=Document(p)
print('bytes', p.stat().st_size)
print('paragraphs', len(d.paragraphs), 'tables', len(d.tables))
print('capture_boxes', sum('CAPTURA A INCORPORAR' in t.cell(0,0).text for t in d.tables))
print('headings', [x.text for x in d.paragraphs if x.style.name.startswith('Heading')])
