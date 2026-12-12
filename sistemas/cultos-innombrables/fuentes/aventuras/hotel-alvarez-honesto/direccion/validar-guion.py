"""Comprobaciones acotadas de integridad, cobertura y estructura editorial."""
from pathlib import Path
import hashlib, json, re, sys, zipfile
from lxml import etree

sys.stdout.reconfigure(encoding='utf-8')
BASE=Path(__file__).resolve().parent
ADVENTURE=BASE.parent
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
scripts=[ADVENTURE/'tareas/descomposicion-escenas/S00-encargo-mara/guion-direccion-v2.md',*sorted((ADVENTURE/'tareas/guiones-restantes').glob('S*/guion-direccion-v2.md'))]
assert len(scripts)==12
with zipfile.ZipFile(BASE/'guion-completo.docx') as z:
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    root=etree.fromstring(z.read('word/document.xml'))
    text=' '.join(root.xpath('//w:t/text()',namespaces=ns))
norm=lambda x: re.sub(r'[^\w]+','',x).lower()
content=norm(text)
coverage=[]
for path in scripts:
    source=path.read_text(encoding='utf-8')
    quotes=re.findall(r'«([^»]+)»',source)
    spoken=re.findall(r'^>\s*—([^\n]+)',source,re.M)
    candidates=sorted(set(quotes+spoken))
    missing=[s for s in candidates if norm(s) not in content]
    # Es el nombre de una categoría de dificultad, no un parlamento omitido.
    missing_dialogue=[s for s in missing if s!='extremadamente difícil']
    assert not missing_dialogue,(str(path),missing_dialogue)
    coverage.append({'fuente':path.relative_to(ADVENTURE).as_posix(),'fragmentos_entre_comillas_o_dialogados':len(candidates),'faltan_dialogos':missing_dialogue,'etiquetas_no_dialogadas_no_reproducidas':[s for s in missing if s=='extremadamente difícil']})

assert sha(ADVENTURE/'originales/c55841dd79d269df-hotel.pdf')=='c55841dd79d269df3cf8f94f9fdf03b59249f82c3ccea2e247526eff17fc099e'
assert sha(ADVENTURE/'extracciones/c55841dd79d269df.json')=='7004d3fea2c104d7bf5d0adee07c5ad18a0a921d23c69e5a5de949f7e8cfd2c5'
assert sha(ADVENTURE/'tareas/desarrollo-escenario/mapa-orientacion-jugadores-v1.png')=='22c0f6eb41e61c1671945656c7473ab96c88790f202e73d8eab5afbe311d183b'
data=json.loads((BASE/'contenido-editorial.json').read_text(encoding='utf-8'))
cast=json.loads((BASE/'reparto-personajes.json').read_text(encoding='utf-8'))
cast_blocks=[b for b in data['bloques'] if b['tipo']=='reparto']
assert len(cast_blocks)==1 and cast_blocks[0]['entradas']==cast['entradas']
assert len(cast['entradas'])==12
for entry in cast['entradas']:
    for key in ('nombre','descripcion','comportamiento','objetivo'):
        assert entry[key] and norm(entry[key]) in content,(entry['nombre'],key)
    for reference in entry['fuentes']:
        assert (ADVENTURE/reference['ruta']).is_file(),reference
old_data=json.loads((BASE/'versiones/2026-12-09/contenido-editorial.json').read_text(encoding='utf-8'))
background_path=ADVENTURE/'tareas/trasfondo-mara-bohdan/decision-v1.json'
background=json.loads(background_path.read_text(encoding='utf-8'))
notes=[b for b in data['bloques'] if b.get('id')==background['id']]
assert len(notes)==1 and notes[0]['tipo']=='direccion'
assert notes[0]['texto']=='**Trasfondo reservado — Bohdan.** '+background['texto_guion']
assert norm(background['texto_guion']) in content
unchanged=[b for b in data['bloques'] if b.get('id')!=background['id']]
assert unchanged==old_data['bloques'],'Hay cambios distintos del trasfondo aprobado'
def scene_blocks(items):
    first=next(i for i,b in enumerate(items) if b['tipo']=='escena')
    last=next(i for i,b in enumerate(items) if b['tipo']=='seccion' and b.get('id')=='referencias')
    return items[first:last]
assert scene_blocks(unchanged)==scene_blocks(old_data['bloques']),'Se alteraron las escenas aparte de la nota reservada'
for block in data['bloques']:
    if block['tipo']=='narracion': assert '**[' not in block['texto'],block
assert 'momento la advertencia' not in text
assert 'las ramas las ramas' not in text
assert 'B1–la decisión' not in text
assert '12 horas' in text and 'v + 5 − h' in text and 'Entereza + C contra 15' in text
receipts=json.loads((ADVENTURE/'tareas/guiones-restantes/revision/lecturas-manual.json').read_text(encoding='utf-8'))
for receipt in receipts:
    evidence=receipt['evidence']
    assert evidence['citation_verified']
    assert evidence['requested_context']=={'edition':'unknown','mode':'rol','expansions':[]}

result=json.loads((BASE/'comprobaciones.json').read_text(encoding='utf-8'))
result.update({'fichas_reparto_verificadas':12,'escenas_sin_cambios_respecto_a_v1':True,'cobertura_dialogos':coverage,'fragmentos_verificados':sum(c['fragmentos_entre_comillas_o_dialogados'] for c in coverage),'integridad_original_y_extraccion':True,'integridad_recurso_R05':True,'recibos_mecanicos_heredados':len(receipts),'renderizado_disponible':False,'motivo_renderizado':'El renderizador empaquetado falla: LibreOffice soffice.exe was not found on PATH. Word.Application tampoco está registrado.','paginacion_visual_verificada':False,'pdf_final_generado':False})
result.pop('escenas_sin_cambios_respecto_a_v1',None)
result.update({'unico_cambio_respecto_a_v2':'Nota de dirección privada en S00: trasfondo aprobado de Mara sobre Bohdan.','trasfondo_fuera_de_dialogos_y_narracion':True,'reparto_sin_cambios':True})
(BASE/'comprobaciones.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

paths=set(scripts)
paths.update((ADVENTURE/'tareas/guiones-restantes').glob('S*/hoja-direccion-v2.md'))
paths.update([ADVENTURE/'aventura.md',ADVENTURE/'reglas.md',ADVENTURE/'sesiones/01/preparacion.md',ADVENTURE/'originales/c55841dd79d269df-hotel.pdf',ADVENTURE/'extracciones/c55841dd79d269df.json',ADVENTURE/'tareas/guiones-restantes/indice-v2.md',ADVENTURE/'tareas/guiones-restantes/revision/auditoria.md',ADVENTURE/'tareas/guiones-restantes/revision/tiradas.md',ADVENTURE/'tareas/guiones-restantes/revision/lecturas-manual.json'])
paths.update((ADVENTURE/'tareas/descomposicion-escenas/S00-encargo-mara').glob('*v2.json'))
paths.update([ADVENTURE/'tareas/descomposicion-escenas/fichas-base-escenas.md',ADVENTURE/'tareas/descomposicion-escenas/propuesta-estructura.md'])
paths.update((ADVENTURE/'tareas/desarrollo-escenario').glob('*.md'))
paths.update([ADVENTURE/'tareas/desarrollo-escenario/mapa-orientacion-jugadores-v1.png',ADVENTURE/'tareas/desarrollo-escenario/plano-esquematico.svg'])
paths.add(BASE/'reparto-personajes.json')
paths.add(background_path)
manifest={'id':'hotel-consolidated-gm-script-review-v2','revision':2,'revision_anterior':'dependencias-v1.json','estado':'edicion-de-revision-no-definitiva','publico':'dj','edicion_fuente':'unknown','alcance':'Página de personajes ampliada a petición de Iván el 9 de diciembre; escenas intactas. Publicación editorial derivada; no modifica fuentes, canon ni decisiones creativas.','orden_escenas':[b['id'] for b in data['bloques'] if b['tipo']=='escena'],'entradas':[{'ruta':p.relative_to(ADVENTURE).as_posix(),'sha256':sha(p)} for p in sorted(paths)],'correspondencia':[{'escena':re.search(r'scene_id: (\S+)',p.read_text(encoding='utf-8')).group(1),'guion_vigente':p.relative_to(ADVENTURE).as_posix(),'localizadores':'Ver referencias mecánicas junto al pasaje; aventura PDF 1–4 / pp. 20–23.','criterio':'Selección de contenido jugable; narración y diálogo conservados; instrucciones comunes consolidadas; metadatos e historial omitidos.'} for p in scripts],'reparto':{'fuente':'reparto-personajes.json','fichas':12,'localizadores_por_personaje':True,'tipo':'resumen-editorial-dj'},'salidas':[{'ruta':p.name,'sha256':sha(p)} for p in [BASE/'guion-completo.docx',BASE/'contenido-editorial.json',BASE/'preparar-contenido.py',BASE/'generar-guion.py',BASE/'validar-guion.py']],'recursos_separados':{'R05':'tareas/desarrollo-escenario/mapa-orientacion-jugadores-v1.png','R01':'tareas/desarrollo-escenario/plano-esquematico.svg'}}
repo=next(p for p in ADVENTURE.parents if (p/'AGENTS.md').is_file())
manifest.update({'id':'hotel-consolidated-gm-script-review-v3','revision':3,'revision_anterior':'dependencias-v2.json','alcance':'Trasfondo reservado aprobado por Iván el 10 de diciembre: certeza de Mara sobre la tapadera de Bohdan, sin relevancia operativa en esta aventura. Resto del guion conservado.','trasfondo':{'decision':background_path.relative_to(ADVENTURE).as_posix(),'sha256':sha(background_path),'estado':background['estado'],'perspectiva':background['perspectiva']},'consultas_continuidad':[{'ruta_desde_raiz_repositorio':r['ruta_desde_raiz_repositorio'],'sha256':sha(repo/r['ruta_desde_raiz_repositorio']),'localizador':r['localizador']} for r in background['continuidad']]})
(BASE/'dependencias-v3.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'escenas':result['escenas'],'palabras':result['palabras_cuerpo_e_indice'],'fragmentos_cotejados':result['fragmentos_verificados'],'omisiones_dialogo':0,'recibos_mecanicos':len(receipts),'sha256':sha(BASE/'guion-completo.docx')},ensure_ascii=False,indent=2))
