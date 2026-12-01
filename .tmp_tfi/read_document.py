from docx import Document
import sys
sys.stdout.reconfigure(encoding='utf-8')
d=Document('Carpeta_TFI_JALU_Personalizada.docx')
for i,p in enumerate(d.paragraphs):
 if 116<=i<=135: print('P',i,repr(p.text),p.style.name)
t=d.tables[10]
for ri,row in enumerate(t.rows): print('T10',ri,repr(' || '.join(c.text.replace('\n',' / ') for c in row.cells)))
for s in ['Normal','List Bullet','Heading 1','Heading 2']:
 st=d.styles[s]; print('STYLE',s,st.font.name,st.font.size,st.font.bold,st.font.color.rgb if st.font.color else None)
