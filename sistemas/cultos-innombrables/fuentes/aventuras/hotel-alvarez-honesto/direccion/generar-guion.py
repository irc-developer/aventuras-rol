"""Genera el Word editable desde la selección editorial local, sin red."""
from pathlib import Path
from datetime import datetime
import hashlib, json, re, zipfile
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE/'contenido-editorial.json').read_text(encoding='utf-8'))
BLOCKS = DATA['bloques']
SCENES = [b for b in BLOCKS if b['tipo']=='escena']
OUTPUT = BASE/'guion-completo.docx'
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Mm(210), Mm(297)
sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Mm(18)
sec.header_distance = sec.footer_distance = Mm(8)

def font(style, size=11, bold=False, italic=False):
    style.font.name = 'Arial'
    style.font.size = Pt(size)
    style.font.color.rgb = RGBColor(0,0,0)
    style.font.bold, style.font.italic = bold, italic
    pr = style.element.get_or_add_rPr()
    fonts = pr.find(qn('w:rFonts'))
    if fonts is not None:
        for attr in list(fonts.attrib):
            if attr.endswith('Theme'): del fonts.attrib[attr]
        for key in ('ascii','hAnsi','eastAsia','cs'): fonts.set(qn('w:'+key),'Arial')
    lang = OxmlElement('w:lang'); lang.set(qn('w:val'),'es-ES'); pr.append(lang)

normal = doc.styles['Normal']; font(normal)
normal.paragraph_format.line_spacing = 1.08
normal.paragraph_format.space_after = Pt(4)
normal.paragraph_format.widow_control = True
for name,size in [('Title',17),('Heading 1',13),('Heading 2',11.5),('Heading 3',11)]:
    st=doc.styles[name]; font(st,size,True)
    st.paragraph_format.space_before=Pt(10 if name=='Heading 1' else 6)
    st.paragraph_format.space_after=Pt(4)
    st.paragraph_format.keep_with_next=True
    st.paragraph_format.keep_together=True
    st.paragraph_format.page_break_before=False
    for border in st.element.xpath('./w:pPr/w:pBdr'): border.getparent().remove(border)
for name,size in [('Header',8),('Footer',8),('Subtitle',10)]: font(doc.styles[name],size)
for name,size,bold,italic in [('Narración',11,False,False),('Diálogo',11,False,False),('Condición',11,True,False),('Mecánica',10.5,False,False),('Recurso',10,True,False),('Transición',10.5,False,True),('Activación',10.5,False,True),('Índice',10.5,False,False),('Tabla compacta',10.5,False,False)]:
    st = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    st.base_style=normal; font(st,size,bold,italic)
    st.paragraph_format.space_after=Pt(4)
    st.paragraph_format.widow_control=True
    st.paragraph_format.keep_together=True
for name in ['Narración','Diálogo']:
    doc.styles[name].paragraph_format.left_indent=Mm(5)
    doc.styles[name].paragraph_format.right_indent=Mm(3)
doc.styles['Condición'].paragraph_format.keep_with_next=True
doc.styles['Recurso'].paragraph_format.space_before=Pt(2)
doc.styles['Índice'].paragraph_format.space_after=Pt(2)
doc.styles['Tabla compacta'].paragraph_format.space_after=Pt(3)
cast_style=doc.styles.add_style('Ficha de personaje', WD_STYLE_TYPE.PARAGRAPH)
cast_style.base_style=normal
font(cast_style,11)
cast_style.paragraph_format.line_spacing=1.05
cast_style.paragraph_format.space_after=Pt(4)
cast_style.paragraph_format.keep_together=True
cast_style.paragraph_format.widow_control=True

def plain(text):
    text=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',text)
    return text.replace('`','').replace('**','')

def rich(p,text):
    text=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',text).replace('`','')
    for i,chunk in enumerate(re.split(r'\*\*(.*?)\*\*',text)):
        r=p.add_run(chunk)
        if i%2: r.bold=True

def field(p,instruction,result='—'):
    r=p.add_run(); start=OxmlElement('w:fldChar'); start.set(qn('w:fldCharType'),'begin'); start.set(qn('w:dirty'),'true'); r._r.append(start)
    ins=OxmlElement('w:instrText'); ins.set(qn('xml:space'),'preserve'); ins.text=' '+instruction+' '; p.add_run()._r.append(ins)
    sep=OxmlElement('w:fldChar'); sep.set(qn('w:fldCharType'),'separate'); p.add_run()._r.append(sep)
    p.add_run(result)
    end=OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'),'end'); p.add_run()._r.append(end)

def bookmark(p,key):
    start=OxmlElement('w:bookmarkStart'); start.set(qn('w:id'),str(len(bookmarks)+1)); start.set(qn('w:name'),key)
    end=OxmlElement('w:bookmarkEnd'); end.set(qn('w:id'),start.get(qn('w:id')))
    p._p.insert(0,start); p._p.append(end); bookmarks.append(key)

def link(p,key,text):
    h=OxmlElement('w:hyperlink'); h.set(qn('w:anchor'),key); h.set(qn('w:history'),'1')
    r=OxmlElement('w:r'); t=OxmlElement('w:t'); t.text=text; r.append(t); h.append(r); p._p.append(h)

def setup_table(table,widths):
    table.autofit=False
    for col,w in zip(table.columns,widths): col.width=Mm(w)
    tblpr=table._tbl.tblPr
    borders=OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        e=OxmlElement('w:'+edge); e.set(qn('w:val'),'nil'); borders.append(e)
    tblpr.append(borders)
    for row in table.rows:
        trpr=row._tr.get_or_add_trPr(); trpr.append(OxmlElement('w:cantSplit'))
        for cell,w in zip(row.cells,widths):
            cell.width=Mm(w)
            tcpr=cell._tc.get_or_add_tcPr()
            margins=OxmlElement('w:tcMar')
            for edge,val in [('top','20'),('bottom','20'),('left','40'),('right','60')]:
                e=OxmlElement('w:'+edge); e.set(qn('w:w'),val); e.set(qn('w:type'),'dxa'); margins.append(e)
            tcpr.append(margins)
            for p in cell.paragraphs: p.style=doc.styles['Tabla compacta']

bookmarks=[]
hp=sec.header.paragraphs[0]
hp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
field(hp,'STYLEREF "Heading 1"','Hotel Álvarez-Honesto')
fp=sec.footer.paragraphs[0]
fp.alignment=WD_ALIGN_PARAGRAPH.LEFT
fp.add_run('Edición de revisión para el DJ')
tab=OxmlElement('w:ptab')
for k,v in [('alignment','right'),('relativeTo','margin'),('leader','none')]: tab.set(qn('w:'+k),v)
fp.add_run()._r.append(tab)
fp.add_run('Página '); field(fp,'PAGE','1')
settings=doc.settings.element
uf=OxmlElement('w:updateFields'); uf.set(qn('w:val'),'true'); settings.append(uf)

for b in BLOCKS:
    kind,text=b['tipo'],b['texto']
    if kind=='titulo': rich(doc.add_paragraph(style='Title'),text)
    elif kind=='subtitulo_documento': rich(doc.add_paragraph(style='Subtitle'),text.replace(' · ','. '))
    elif kind in ('escena','seccion'):
        p=doc.add_paragraph(style='Heading 1'); rich(p,text); bookmark(p,b['id'])
        if b.get('id') in ('S00','referencias'): p.paragraph_format.page_break_before=True
    elif kind=='subtitulo': rich(doc.add_paragraph(style='Heading 2'),text)
    elif kind=='reparto':
        p=doc.add_paragraph(style='Heading 1'); rich(p,text); bookmark(p,b['id'])
        p.paragraph_format.page_break_before=True
        for entry in b['entradas']:
            p=doc.add_paragraph(style='Ficha de personaje')
            p.add_run(entry['nombre']+'. ').bold=True
            rich(p,entry['descripcion']+' **Conducta:** '+entry['comportamiento']+' **Objetivo:** '+entry['objetivo'])
    elif kind=='indice':
        p=doc.add_paragraph('Índice de escenas',style='Heading 2'); bookmark(p,'indice')
        table=doc.add_table(rows=1,cols=3)
        for c,t in zip(table.rows[0].cells,['Escena','Uso en mesa','Pág.']): c.text=t
        for s in SCENES:
            cells=table.add_row().cells
            link(cells[0].paragraphs[0],s['id'],s['texto'])
            cells[1].text=s['clase']
            field(cells[2].paragraphs[0],f'PAGEREF {s["id"]} \\h')
            cells[2].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.RIGHT
        setup_table(table,[104,57,13])
        for p in table.rows[0].cells:
            for r in p.paragraphs[0].runs: r.bold=True
        p=doc.add_paragraph('Los enlaces permiten saltar a las escenas. Word debe actualizar los campos para mostrar sus páginas (Ctrl+A, F9).',style='Recurso')
        p=doc.add_paragraph(style='Índice')
        link(p,'personajes','Personajes: guía de interpretación')
        p.add_run(' — página '); field(p,'PAGEREF personajes \\h')
    elif kind=='tabla':
        table=doc.add_table(rows=1,cols=len(b['columnas']))
        for c,t in zip(table.rows[0].cells,b['columnas']): c.text=t
        for row in b['filas']:
            for c,t in zip(table.add_row().cells,row): rich(c.paragraphs[0],t)
        setup_table(table,[35,139] if len(b['columnas'])==2 else [30,66,78])
        repeat=OxmlElement('w:tblHeader'); table.rows[0]._tr.get_or_add_trPr().append(repeat)
        for c in table.rows[0].cells:
            c.paragraphs[0].paragraph_format.keep_with_next=True
            for r in c.paragraphs[0].runs: r.bold=True
    else:
        styles={'direccion':'Normal','activacion':'Activación','dialogo':'Diálogo','narracion':'Narración','condicion':'Condición','mecanica':'Mecánica','recurso':'Recurso','transicion':'Transición'}
        # Las etiquetas originales se transforman en convenciones tipográficas.
        tag=re.match(r'^\*\*\[([^\]]+)\]\*\*\s*',text)
        if tag:
            label=tag.group(1); text=text[tag.end():]
            if label.startswith('TRANSICIÓN'): kind='transicion'
            elif label.startswith(('DESENCADENANTE','CONDICIONAL')): kind='condicion'
            elif label=='PAUSA': text='**Pausa.** '+text
            elif label=='IMPROVISACIÓN': text='**Improvisación.** '+text
        p=doc.add_paragraph(style=styles[kind])
        if kind=='dialogo':
            p.add_run(b.get('personaje','Mara')+': ').bold=True
            rich(p,'«'+text.strip('«»— ')+'»')
        elif kind=='narracion':
            p.add_run('Narración: ').bold=True; rich(p,text)
        elif kind=='mecanica':
            p.add_run('Tirada / regla: ').bold=True; rich(p,text)
        elif kind=='transicion':
            p.add_run('Transición: ').bold=True; rich(p,text)
        else: rich(p,text)
        if len(plain(text).split())<85: p.paragraph_format.keep_together=True

props=doc.core_properties
props.title=DATA['titulo']+' — guion de dirección'
props.subject='Edición editorial de revisión para el Director de Juego'
props.author=''; props.last_modified_by=''; props.keywords='Director de Juego, revisión, Cultos Innombrables'
props.comments='Documento derivado editable. Fuentes preservadas en la aventura.'
props.language='es-ES'
props.created=datetime(2026,12,5,12,0,0)
props.modified=datetime(2026,12,10,12,0,0)
doc.save(OUTPUT)

with zipfile.ZipFile(OUTPUT) as z:
    assert z.testzip() is None
    from lxml import etree
    root=etree.fromstring(z.read('word/document.xml'))
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    text=' '.join(root.xpath('//w:t/text()',namespaces=ns))
    headings=root.xpath('//w:p[w:pPr/w:pStyle[@w:val="Heading1"]]',namespaces=ns)
    scene_titles=[''.join(p.xpath('.//w:t/text()',namespaces=ns)) for p in headings if re.match(r'^S\d', ''.join(p.xpath('.//w:t/text()',namespaces=ns)))]
    assert len(scene_titles)==12
    assert not root.xpath('//w:drawing | //w:pict',namespaces=ns)
    assert '�' not in text
    assert not root.xpath('//w:documentProtection',namespaces=ns)
    assert not root.xpath('//w:shd[@w:fill!="auto" and @w:fill!="FFFFFF"]',namespaces=ns)
    assert len(root.xpath('//w:instrText[contains(.,"PAGEREF")]',namespaces=ns))==13
    assert len(root.xpath('//w:hyperlink[@w:anchor]',namespaces=ns))==13
    for table in root.xpath('//w:tbl',namespaces=ns):
        widths=[int(v) for v in table.xpath('./w:tblGrid/w:gridCol/@w:w',namespaces=ns)]
        assert sum(widths)<=9866, widths
    result={'revision':2,'escenas':len(scene_titles),'orden':scene_titles,'palabras_cuerpo_e_indice':len(re.findall(r'\b[\w]+(?:[’−-][\w]+)*\b',text)), 'criterio_recuento':'Palabras del cuerpo, índice y tablas OOXML; excluye encabezado y pie. Puede diferir del contador de Word.', 'paginas_verificadas':None,'campos_pagina':'13 PAGEREF (12 escenas y reparto), PAGE en pie y STYLEREF en encabezado; requieren actualización en Word','enlaces_internos':13,'fichas_reparto':len(cast['entradas']) if (cast:=next((b for b in BLOCKS if b['tipo']=='reparto'),None)) else 0,'imagenes_incrustadas':0,'tablas':len(doc.tables),'integridad_zip':True,'reapertura_python_docx':True,'sha256_docx':hashlib.sha256(OUTPUT.read_bytes()).hexdigest()}
    result['revision']=DATA['version']
    Document(OUTPUT)
    (BASE/'comprobaciones.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
