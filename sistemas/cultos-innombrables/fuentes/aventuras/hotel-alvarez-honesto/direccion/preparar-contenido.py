from pathlib import Path
import json, re

BASE = Path(__file__).resolve().parent
ADVENTURE = BASE.parent
blocks = []
def add(kind, text, **extra):
    blocks.append(dict(tipo=kind, texto=text, **extra))
def prose(text):
    for line in text.strip().split('\n'):
        if line.strip(): add('direccion', line.strip())
def scene(key, title, classification, activation):
    add('escena', f'{key} — {title}', id=key, clase=classification)
    add('activacion', activation)
def say(name, text): add('dialogo', text, personaje=name)
def read(text): add('narracion', text)
def check(text): add('mecanica', text)
def sub(text): add('subtitulo', text)
def cue(text): add('recurso', text)
def transition(text): add('transicion', text)

add('titulo', 'Una noche en el hotel Álvarez-Honesto')
add('subtitulo_documento', 'Guion de dirección · edición de revisión · uso exclusivo del DJ')
add('seccion', 'La aventura de un vistazo', id='panorama')
prose('''El Coro de la Última Escena ha cerrado la compra del Sillón del Diablo a Elvira Ramírez. Mara Vesper propone a los protagonistas recogerlo en un hotel rural de Aralar y contar lo que observen. Usarlo es voluntario y tiene un coste peligroso. El grupo no aporta el precio de compra.
Elvira quiere entregar el objeto y marcharse con la menor exposición posible. La Fraternita Vera Lucis la vigila y prepara una operación contra quienes considera nigromantes, incluidos los testigos civiles. Su infiltrado, Miguel, observa desde el hotel. Absalón ben Eleazar perdió la subasta y busca apoderarse del Sillón aprovechando el caos que puede provocar con su flauta y los retoños oscuros.
El Coro se interesa por el conocimiento y las rupturas. Mara quiere la recogida y un relato de lo observado; no ha organizado los peligros del hotel ni exige experimentar con el artefacto. Los protagonistas pueden negociar, investigar, pedir ayuda, proteger a otros, retirarse o rechazar el encargo.
No hay una duración acordada. El orden del índice sirve para consultar la aventura: las conversaciones y los indicios pueden intercalarse; las amenazas actúan solo mientras conserven medios y oportunidad. S07b permanece como variante pendiente. Las líneas y acotaciones de los guiones v2 se reúnen aquí para revisión; su inclusión no supone aprobar las propuestas todavía abiertas.''')
sub('El hotel y el estado de la situación')
prose('''Caserío reformado de dos plantas, operativo, acogedor y tradicional; temporada baja. La carretera termina en un pequeño aparcamiento. El pueblo más cercano está a más de media hora. Hay bosque cercano y un claro abierto alrededor de la casa.
Recepción distribuye hacia las zonas comunes; enfrente está la escalera al pasillo de veinte habitaciones. El comedor comunica con el jardín lateral y la cocina. Detrás quedan las dependencias de servicio y la salida posterior. Los tres accesos son entrada principal, puerta del comedor al jardín y salida posterior de servicio. No hay ventanas tácticas ni salidas adicionales establecidas.
El trato se celebra en la sala de reuniones, al final de un pasillo lateral corto. La caja del Sillón se guarda en la sala de estar, próxima pero distinta, cerrada y vigilada desde la descarga hasta la entrega. Quién custodia la llave y cómo se organiza esa vigilancia siguen por concretar; no añadas un guardia por defecto.
Antes de cambiar de escena, sitúa a las personas, la caja y la flauta; distingue lo que cada cual vio, le contaron o supone. Presenta solo señales perceptibles. Los PNJ no recuperan información, posiciones ni recursos perdidos por pasar a otro apartado. Hablar, recibir información evidente y decidir no requieren tiradas.''')
add('indice', 'Índice de escenas')

scene('S00', 'El encargo de Mara', 'Inicio; prescindible si se resume el encargo', 'Reunión presencial discreta con Mara antes del viaje. No presupongas que los protagonistas se sientan, escuchan o aceptan.')
prose('''Mara empieza cálida, precisa y útil: la Directora. Una pregunta cada vez, sin metáforas teatrales constantes. Ante algo imprevisto puede pasar brevemente a la Analista: voz más neutra, pide un detalle y espera; después vuelve a la logística. Su atención al riesgo puede preceder al consuelo una vez, sin sonrisa cruel ni amenaza.
Debe comunicar sin tirada: Elvira, objeto y hotel; compra cerrada a cargo del Coro; recogida e informe; promesa de conocimiento, coste peligroso y uso opcional. Si cortan la reunión, anota qué no llegaron a oír. El Sillón no está presente.
Mara conoce el encargo y lo atribuido al objeto. No le atribuyas el asalto, Miguel, Absalón, la flauta ni los mecanismos exactos del Sillón. Reserva su objetivo secreto y la Audiencia del Telón. Ningún gesto suyo tiene efecto sobrenatural.''')

# Se conserva la conversación desarrollada. La selección elimina metadatos,
# duplicaciones explicativas y notas sobre el proceso de desarrollo.
source = (ADVENTURE/'tareas/descomposicion-escenas/S00-encargo-mara/guion-direccion-v2.md').read_text(encoding='utf-8')
body = source[source.index('## Apertura'):source.index('## Atmósfera, acontecimientos y recursos')]
body = body.replace('> Espera un momento antes de continuar.', '**[PAUSA]** Espera un momento antes de continuar.')
body = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', body)
speaker = 'Mara'
skip_prefixes = ('**Información disponible:', '**Información:', '**Entorno:', '**Situación:')
for paragraph in re.split(r'\n\s*\n', body):
    paragraph = paragraph.strip()
    if not paragraph: continue
    if paragraph.startswith(skip_prefixes): continue
    if paragraph.startswith('## Apertura'): sub('Apertura'); continue
    if paragraph.startswith('## Momentos'): sub('Conversación flexible'); continue
    if paragraph.startswith('## Conversación'): sub('Respuestas por temas'); continue
    if paragraph.startswith('## Ramas'): sub('Ramas y consecuencias'); continue
    if paragraph.startswith('### '):
        title = paragraph[4:]
        sub(title); continue
    if paragraph.startswith('**[PNJ') or paragraph in ('**[LEER]**', '**[LEER — cierre opcional, solo si se marchan]**'):
        if 'cierre opcional' in paragraph: add('condicion','Solo si se marchan tras aceptar:')
        continue
    if paragraph.startswith('|'):
        rows = [r for r in paragraph.splitlines() if not re.match(r'^\|\s*[-:]',r)]
        for row in rows[1:]:
            cells = [c.strip() for c in row.strip('|').split('|')]
            if len(cells)==3:
                add('condicion',cells[0]); say('Mara',cells[1]); add('direccion',cells[2])
            elif len(cells)==4:
                # Las ramas ya tratadas no vuelven a repetir toda la logística.
                if cells[0].startswith(('**C2','**C3','**C6')):
                    add('condicion',cells[0])
                    for quote in re.findall('«([^»]+)»',cells[1]): say('Mara',quote)
                    add('direccion',cells[3])
        continue
    if paragraph.startswith('>'):
        for line in paragraph.splitlines():
            text = re.sub(r'^>\s?', '', line).strip()
            if not text: continue
            if text.startswith('**['): add('direccion',text)
            elif text.startswith('—'): say(speaker,text[1:])
            else: read(text)
        continue
    if paragraph.startswith('Detente aquí.'):
        transition('El viaje empieza cuando el grupo decida partir. Continúa en S01.'); continue
    if paragraph.startswith('**[DIRECCIÓN]** Esta formulación'):
        prose('No recites daños, horas, tortura, degeneración ni pruebas de estabilidad: son información privada del objeto. Si cambia lo que Mara sabe, revisa su respuesta.'); continue
    if paragraph.startswith('**[DIRECCIÓN]** Si esta línea duplica'):
        prose('Si el grupo ya resumió el encargo, basta con «Sí. Eso es». No concretes cantidad, banco, justificante ni quién efectuó el pago.'); continue
    paragraph = paragraph.replace('B1–B5 son unidades de consulta. ', '').replace('La compra cerrada viene de la decisión actual de Iván; ', '')
    paragraph = paragraph.replace('las ramas C2–C4', 'las ramas de desconfianza, negociación o rechazo')
    # Las frases entre comillas insertas en instrucciones permanecen literales.
    add('direccion',paragraph)
prose('''La reunión no fija un reloj. Discutir o aplazar no acelera a las facciones; si cambia la cita, establece el tiempo de ficción antes de resolver qué sigue siendo viable. Si la conversación resulta incómoda fuera de ficción, pausa o resume con el procedimiento de la mesa.
Si solo parte del grupo acepta, anota quién asume la tarea y qué sabe cada cual. Un plan alternativo necesita acuerdo efectivo con Elvira; no modifica el hotel a distancia. La reunión puede terminar sin viaje.''')
check('M1 — Solo ante un engaño operativo relevante, incierto y con consecuencias para un compromiso concreto: C + Intelecto + Subterfugio contra 30. Mara no tira ni necesita ficha. Adaptación de mesa autorizada para S00; no se extiende a negociación sincera, preguntas, desconfianza o rechazo. Éxito: admite esa afirmación para ese acuerdo. Fracaso: pide confirmación y mantiene disponible el encargo. Críticos y pifias, dentro de la acción declarada. Manual, PDF 25, 40–41 / pp. 23, 38–39.')
say('Mara, si el engaño tiene éxito', 'De acuerdo. Trabajemos con eso')
say('Mara, si el engaño fracasa', 'Eso prefiero comprobarlo con Elvira antes de cambiar nada')
cue('R05 se reserva hasta que conozcan el hotel; no se presenta por defecto en este encargo. No hay un documento de encargo para entregar.')
transition('Antes de S01, concreta cita, reconocimiento ante Elvira, contacto con Mara y destino posterior; anota solo apoyos concedidos y condiciones aceptadas. Aplazamiento o rechazo no llevan automáticamente al hotel.')

scene('S01','Llegada y primera lectura del hotel','Llegada; comprimible','Al alcanzar el hotel. Elvira puede llegar antes, durante o después.')
read('La carretera termina en un pequeño aparcamiento. Un camino corto lleva a la entrada; la fachada queda a la vista. A un lado se abre el jardín, y el bosque rodea el claro sin cerrarse sobre la casa.')
say('Laura','Buenas tardes. ¿Tienen reserva? Si buscan a alguien, puedo avisarle cuando llegue')
prose('Laura orienta por recepción, comedor y habitaciones desde lo que sabe. La sala de estar solo está cerrada desde que la caja se guarda allí. Si llegan con Elvira, Aitor puede ayudar con la descarga; antes de eso no conoce la caja. Da espacio para explorar, preguntar o retirarse.')
say('Laura, si esperan','Si quieren esperar, pueden hacerlo en el comedor. Les aviso cuando sepa algo')
check('Llegada y orientación sin prueba. Si buscan indicios: P1, vehículos ocultos, dificultad 19; P2, figuras en el bosque, 21. Procedimiento en S04.')
cue('MOSTRAR MAPA R05: orientación del hotel, cuando lo consulten y conozcan esos espacios. Nunca el plano privado del DJ.')
transition('S02 para conversar, S03 para el trato o S04 para inspeccionar, en cualquier orden. La retirada no desencadena el ataque.')

scene('S02','El hotel habitado','Opcional y repetible','Conversaciones u observación en recepción, comedor, jardín y zonas accesibles. Retoma solo los encuentros que interesen al grupo.')
read('Desde el comedor llega el ritmo normal del servicio.')
prose('Los huéspedes tienen asuntos propios; nadie se presenta como pista. Consulta el reparto compartido para conocimientos y ocupaciones. Si cambia la situación, cada conversación parte de lo que ese PNJ pudo averiguar; Miguel no revela su papel solo por mostrarse nervioso.')
say('Beatriz','¿También han venido por el paisaje o les trae aquí otra cosa?')
say('Marcos','¿Nos conocemos? Si es por el trabajo, prefiero no hablarlo')
add('condicion','Solo después de ayudar a descargar la caja:')
say('Aitor','La caja está guardada. Elvira pidió que no se abriera hasta el trato')
say('Miguel','Hay gente que trae sus problemas y espera que los demás los llamemos milagros')
say('Beatriz, al terminar la charla','Bueno, les dejo con lo suyo. Si luego les apetece hablar, estaré por aquí')
check('Sin prueba para charla, preguntas o negativa. Si surge un engaño enfrentado relevante, consulta la referencia común; Miguel y los huéspedes carecen de perfil numérico cerrado.')
cue('R05 sirve para orientar; no muestra secretos ni posiciones de personajes.')
transition('Intercala con S03–S05. Las conversaciones pueden repetirse u omitirse; si una intervención ya ha empezado, atiende su estado real.')

scene('S03','Trato con Elvira y transferencia','Central para la recogida','Cuando Elvira y los protagonistas acuerdan reunirse. Trato en reuniones; caja en la sala de estar hasta el traspaso.')
read('Elvira llega con prisa medida. Mira a cada persona antes de sentarse. Al hablar del trato, vuelve al mismo punto: que nadie haga perder tiempo ni cambie los términos.')
say('Elvira','Hay trato, ¿no? La compra está cerrada. ¿Quién se hace cargo de la caja?')
prose('Elvira quiere concluir y reducir su exposición. Confirma la identidad de quien recibe. El Coro ya cerró la compra: no exijas otro pago ni inventes una transferencia. Se puede preguntar, examinar, negociar el modo de entrega, aplazar o rechazar.')
say('Elvira, si preguntan por qué no lo usó','No me siento en cosas que no entiendo')
prose('Acordad cómo se abre y traslada la caja. Custodio y llave siguen por concretar; no añadas vigilantes ni guardias. Actualiza la ubicación solo cuando el objeto se mueva, y el conocimiento de quienes lo presencien.')
say('Elvira','Si estamos de acuerdo, vamos a por la caja. Si necesitan aclarar otra cosa, díganlo ahora')
sub('Al ver el Sillón')
prose('Madera y cuero en conservación sorprendente, de estilo muy antiguo. La madera imita escamas octogonales; los brazos parecen miembros momificados de una criatura antediluviana. El cuero tiene una tonalidad enfermiza. No revela su funcionamiento por el mero hecho de recibirlo. Descripción condensada de la aventura, PDF 1 / p. 20.')
check('P5 — Investigar la naturaleza o funcionamiento del Sillón verdadero: C + Intelecto + Ocultismo contra 22. Éxito: información pertinente del objeto, distinguiendo historia y mecánica. Fracaso: no obtiene esa explicación por esta vía; no exige probarlo ni invalida otras pruebas. Buscar información del falso sillón en internet es trivial y no usa P5. Aventura, PDF 1 / p. 20.')
check('Engaño frente a Elvira: oposición de la referencia común. Combate con ella: discrepancias pendientes, sin corregir su ficha silenciosamente. Uso voluntario del Sillón: referencia final; nunca requisito de entrega.')
transition('Entrega: el grupo decide dónde guardar, examinar o transportar la caja. Aplazamiento o rechazo: no fuerces la adquisición. S02, S04 o las amenazas que sigan viables; S09 si concluyen y se marchan.')

scene('S04','Indicios de vigilancia y preparación','Opcional; puede intercalarse','Cuando observen camino lateral, bosque, fachada, antena o carretera. Cada señal necesita posición y fase compatibles.')
read('Desde el camino, unas formas junto al bosque no destacan al principio.')
add('condicion','Más tarde, solo si Miguel llama y hay alguien observable:')
read('Una llamada breve de Miguel corta el silencio; a distancia, alguien se mueve donde cuesta distinguir personas de troncos.')
prose('Miguel fotografía discretamente casa, alrededores y ocupantes. Distingue la observación de vehículos o militares, la interpretación de espionaje y el conocimiento del ataque: una señal no revela el plan completo.')
say('Miguel, si preguntan por las fotos','Me gusta saber dónde estoy')
say('Miguel, si confrontan su desprecio','Jugar con fuerzas que no entienden tiene consecuencias')
check('P1 — Camino lateral con posibilidad de ver vehículos ocultos: C + Intelecto + Percepción contra 19. Éxito: dos furgonetas y su posición observable, sin identificación automática de facción. Fracaso: no las distingue desde ese punto.')
check('P2 — Examinar el bosque con línea de visión: C + Intelecto + Percepción contra 21. Éxito: figuras militares visibles. Fracaso: no logra distinguirlas en ese intento; no demuestra que el bosque esté vacío. P1–P2: dificultades publicadas, combinaciones propuestas por DJ; aventura PDF 2 / p. 21, manual PDF 25 y 40.')
prose('Llamada, sabotaje y bloqueo son fases separadas. Si se impide una, registra qué medios conservan realmente los agentes. Un hallazgo tardío cambia la fase siguiente; no borra el hallazgo. No repitas P1–P2 sin cambio de posición, tiempo, medios o aproximación.')
say('Laura, si la avisan','¿Qué han visto exactamente? ¿Dónde?')
prose('Transmite solo el dato que los protagonistas quieran compartir. Las inferencias del grupo no pasan al conocimiento de todos.')
cue('MOSTRAR MAPA R05 para accesos públicos conocidos; no indica atacantes.')
transition('Preparación, negociación, aviso, retirada o interceptación. No es necesario descubrir estos indicios para recoger el Sillón o abandonar el hotel.')

scene('S05','Absalón y la melodía','Condicional','Si Absalón actúa y su música es perceptible. Exterior, jardín o pasillo según su ubicación real; habitación sin número establecido.')
read('Una melodía de flauta llega desde fuera. Entre las notas se oyen los sonidos del hotel. Cuando cesa, queda un breve silencio.')
say('Absalón, bajando la flauta si se acercan','¿Les molesta la música? Creí que este lugar agradecería algo de compañía')
say('Absalón, si preguntan por el Sillón','He venido por lo mismo que ustedes')
prose('Absalón es el participante derrotado en la subasta; no añadas otro ladrón al duplicar esa mención. Quiere el Sillón y cree que está en reuniones hasta saber otra cosa. Puede tocar fuera y luego subir: registra el desplazamiento y lo que descubre.')
check('P3 — Sonido incierto por la distancia: C + Intelecto + Percepción contra 16. Éxito: oyen la melodía y, solo si la situación lo permite, su dirección. Fracaso: no la oyen desde esa posición; pueden acercarse o verla producirse. No se tira si el sonido es manifiesto. Aventura PDF 2 / p. 21; combinación propuesta por DJ.')
check('P4 — Perciben la melodía y buscan reconocerla: C + Intelecto + Ocultismo contra 18. Éxito: reconocen magia de los Mitos, sin saber automáticamente propósito, flauta o criaturas. Fracaso: no la identifican; no demuestra inocuidad. Aventura PDF 3 / p. 22, glifo cotejado en la revisión previa.')
add('condicion','Si interrumpen la música antes del despertar:')
prose('No actives los retoños por calendario. Las capacidades de la flauta requieren una aplicación pendiente; no resuelvas automáticamente que funciona siempre. Si calla o cambia de manos, tampoco presupongas sueño o desaparición de los retoños.')
say('Absalón, si se retira','Me retiro. Buenas noches')
prose('Si lo siguen, reacciona al seguimiento que pueda detectar. Su intento de robo exige conocer la ubicación, alcanzar el objeto y conservar un medio de salida. Pasadizo y engaño están en las referencias compartidas.')
cue('No hay grabación preparada de la flauta; basta describir el sonido.')
transition('S07a solo si la flauta despierta retoños cercanos; S08 ante oposición directa. La llamada de Miguel y la música pueden coincidir sin ser la misma señal.')

scene('S06','Operación de la Fraternita','Condicional; fases independientes','Cuando la Fraternita conserva objetivo, medios y oportunidad. Registra cada fase que realmente se produzca.')
add('condicion','Si se producen la llamada y la melodía:')
read('Un móvil vibra o suena. Casi a la vez, desde fuera llega una melodía.')
prose('No expliques su relación. Después, solo si el plan sigue viable, el hotel pierde cobertura o la carretera queda bloqueada. Miguel da la señal; impedirlo no crea automáticamente un canal alternativo.')
sub('Plan y fases')
prose('''Veinte atacantes en el plan publicado: 4 bloquean la carretera con dos furgonetas, 4 tiradores cubren desde el bosque y 12 entran en tres grupos de cuatro. Miguel es el infiltrado aparte, sin duplicarlo entre posiciones. No hay balance confirmado para el grupo; cualquier cambio de efectivos requiere registrar una adaptación.
Primero la señal; después sabotaje de antena y bloqueo, aproximación y posiciones; finalmente, si pueden, irrupción por principal, comedor al jardín y servicio posterior. Buscan concentrarse en reuniones y subir a habitaciones. Su creencia sobre dónde está el Sillón puede ser errónea; no traslades la caja para que acierten.
Usan armas silenciadas, reservan granadas para situaciones desesperadas y prefieren morir antes que retirarse. Buscan eliminar o controlar a quienes consideran nigromantes y también a testigos civiles. Una orden de rendición no garantiza salvoconducto. Negociación, distracción, rescate o retirada tienen efectos causales según actores y posiciones.''')
say('Agente, si exige entrega','Dejen el objeto y salgan')
say('Agente, si pide rendición','¡Las manos donde podamos verlas!')
prose('Describe posición y cobertura antes de resolver la respuesta del grupo. Cada fase puede prevenirse, retrasarse o volverse irrelevante. Retira los medios neutralizados del estado activo.')
check('Combate, perfil de Caballero, explosiones y auxilio: referencias compartidas. Miguel no recibe automáticamente la ficha de Caballero. Granadas: tratamiento pendiente; no superpongas cálculos ni las conviertas en causa automática de incendio.')
cue('CONSULTAR PLANO R01, solo DJ, para conexiones; R05 para orientar a jugadores. Ninguno es un mapa táctico.')
transition('S08 si la oposición alcanza al grupo. Negociación, salida o rescate también pueden resolver la fase sin combate.')

scene('S07a','Los retoños oscuros despiertan','Condicional; puede solaparse con S06 y S08','Solo si la flauta despierta retoños próximos y estos llegan. La publicación sitúa su llegada unos minutos después de la irrupción, supeditada a esa causalidad.')
read('Al principio parece un crujido lejano. El mismo crujido vuelve con un ritmo demasiado parejo. En el borde del claro, aquello que parecía tronco se desplaza hacia la casa.')
prose('Cuatro retoños según la fuente. Atacan a cualquiera que vean salvo al portador de la flauta y obedecen mensajes tocados. No son aliados conscientes de la Fraternita. Si son visibles, no exijas cuatro pruebas para percibirlos. Conserva posiciones, portador y mensajes que realmente pueda tocar.')
check('Retoño: Iniciativa C+5; Defensa 14; Aguante 18; Resistencia 54; RD 10; inmunidad al fuego. Aplastar C+9, daño CM+5. Manual PDF 154 / p. 152.')
check('Al contemplarlo como criatura de los Mitos: Entereza + C contra 15, Miedo; pérdida de Estabilidad Mental m si supera, M si falla, reducida por Degeneración, mínimo 0. Si el desequilibrio alcanza o supera Entereza: Entereza + C contra 12; fallo, trauma y pérdida del resto de Estabilidad Mental. No repitas por releer su descripción ni prescribas emociones o acciones del jugador. Manual PDF 58–59 y 154 / pp. 56–57 y 152.')
add('condicion','Si alguien reconoce la flauta:')
prose('Describe que una orden parece cambiar la dirección de un retoño solo si el control se resolvió; deja actuar. El silencio o la pérdida de la flauta no significan sueño, muerte o desaparición. Cambiar de portador no concede conocer el mensaje. La aplicación completa sigue pendiente.')
transition('Huir, proteger, ocultarse, atacar, atraerlos o buscar a Absalón son opciones. S08 si los alcanzan. Si no despiertan, esta escena no ocurre.')

scene('S07b','Incendio y evacuación','Variante pendiente; inactiva','No activar hasta decidir origen, zona, propagación y margen de reacción. El original menciona el incendio sin resolver esos datos.')
add('condicion','Solo si el incidente y estas señales se han establecido:')
read('Un olor acre llega desde el pasillo. Sobre una puerta empieza a formarse una hebra de humo.')
say('Personal, si puede saberlo','¿Dónde está el fuego? ¿Quién necesita ayuda?')
prose('Oler humo no revela su causa. Identifica qué puede verse, qué rutas permanecen abiertas y la exposición real de cada persona. No añadas fuego para impedir una salida ganada. El mapa no determina propagación ni el fuego vuelve vulnerables a los retoños.')
say('Personal, solo si tiene motivos para preguntar','¿Queda alguien arriba?')
prose('La pregunta no crea una víctima atrapada. Sin decisión sobre el incidente, no lo uses como reloj secreto.')
check('Persona en llamas: C + Reflejos + habilidad adecuada al método, dificultad según circunstancias. Exposición menor: daño 1/C; media: C/mM; mayor: mM/mCM (superar/fallar). Superar reduce exposición un nivel; crítico extingue; pifia aumenta un nivel. Ayudantes tiran cada asalto a la misma dificultad; su fallo no añade daño a la víctima. Faltan nivel y dificultad para el caso concreto. Esta tabla no apaga un edificio. Manual PDF 52 / p. 50.')
cue('R05 orienta sobre espacios conocidos; no es un plano de evacuación ni indica zonas de fuego.')
transition('Solo un incendio decidido y activo puede afectar S08–S09. La variante se conserva íntegra para revisión, sin convertirla en evento obligatorio.')

scene('S08','Respuesta a la crisis','Convergencia condicional; no presupone combate','Una amenaza u oposición alcanza a los protagonistas. Usa el lugar y los actores reales del encuentro.')
add('condicion','Solo si se han establecido un golpe y una petición de ayuda:')
read('Al otro lado de la puerta se oye un golpe. Una voz pide ayuda.')
prose('''Sitúa actores, objetivos, personas en peligro, caja y rutas. Fraternita busca eliminar/controlar; Absalón, el objeto; retoños, blancos que perciben salvo portador. Personal y huéspedes responden desde lo que ven. No mezcles facciones de lugares distintos en una sola iniciativa.
Pregunta qué pretenden los protagonistas: objeto, personas, escape, negociación o investigación. Ante ataque, negociación, rescate, separación, rendición o improvisación, resuelve reacciones coherentes de los presentes. Si logran salir o negociar, retira la amenaza resuelta. Que los retoños ataquen a la Fraternita no los hace aliados del grupo. Una rendición no garantiza seguridad.''')
check('Usa combate, terror, auxilio y Pasadizo de las referencias compartidas, además de la ficha de retoño en S07a. Flauta y granadas conservan sus pendientes. No recuperes posiciones o recursos perdidos para sostener el conflicto.')
add('condicion','Si una amenaza ha cesado y la puerta sigue abierta:')
read('Por aquí ya no viene nadie. La puerta sigue abierta')
cue('R05 orienta sobre rutas generales; no posiciona combatientes. R01 solo para el DJ.')
transition('Cuando baja la presión o salen, S09. Una amenaza ausente no entra por cronograma.')

scene('S09','Consecuencias inmediatas y salida','Cierre abierto','Cuando baja la presión, el grupo abandona el hotel o decide retirarse.')
read('El ruido disminuye. Quedan preguntas inmediatas: quién necesita ayuda, qué se llevaron y qué quedó atrás.')
prose('Deja un breve silencio y pregunta qué hacen. Comprueba quién está dónde, daños constatados, quién vio el objeto y qué rutas pudieron recorrer. Una persona ausente no está muerta por falta de escena.')
say('Elvira, si está presente','¿La caja está con ustedes?')
say('Aitor, si está presente y consciente','¿Puedo ayudar a los demás?')
check('Resuelve moribundos y efectos activos antes del epílogo. La atención médica no pausa las pruebas de la víctima si fracasa. Si se usó el Sillón, conserva hora, deuda de daño y vencimiento: terminar la escena no extingue el efecto.')
prose('Ubica el Sillón y quién puede reclamarlo; separa testimonio, suposición y hecho presenciado. Recuperación, abandono, destrucción, pérdida, custodia disputada, retirada sin objeto o supervivencia con coste dependen de lo ocurrido. Búsqueda y captura en Europa es una posibilidad del original, no consecuencia automática.')
say('Elvira, si sigue presente','Cuando sepan qué van a hacer con la caja, avísenme')
transition('Puede cerrar la sesión. S10 si deciden informar o contactar, ahora o después; también pueden no hacerlo. No anticipes consecuencias de campaña.')

scene('S10','Informe al Coro y epílogo','Coda opcional','Si el grupo decide informar y puede comunicarse; usa el lugar o canal establecido en S00.')
read('Mara deja que acabéis de hablar. Antes de responder, guarda un momento de silencio.')
say('Mara','Empezad por lo que os pareció normal')
say('Mara','¿Qué pasó justo antes de que cambiara?')
say('Mara','¿Qué visteis vosotros y qué os contaron?')
say('Mara','¿Qué preferís dejar fuera?')
say('Mara','Gracias por contármelo')
prose('Su interés por rupturas y su prioridad por aprender informan la reacción, con indiferencia sutil al coste. Conoce solo lo comunicado; la información no pasa automáticamente a todo el Coro. Recoger cumplía el encargo sin usar el Sillón. No anticipes recursos, represalias ni gancho obligatorio.')
add('condicion','Ante una contradicción:')
say('Mara','¿Lo visteis los dos o te lo contaron después?')
prose('La contradicción da una pregunta, no una certeza. Si callan, no se hace una prueba para obligar a informar.')
check('Informar o callar no exige prueba. La dificultad 30 de S00 no se extiende automáticamente: su uso para un engaño relevante en S10 sigue pendiente y debe acordarse antes de tirar.')
say('Mara, solo si el contacto quedó establecido','De acuerdo. Lo dejamos aquí. Si queréis añadir algo más adelante, ya sabéis cómo encontrarme')
transition('El informe puede ocurrir por partes o nunca. Termina con lo realmente comunicado, sin cambio automático de Metatrama.')

add('seccion','Referencias compartidas',id='referencias')
sub('Reparto esencial')
add('tabla','',columnas=['Personaje','Interpretación y conocimiento'],filas=[
['Mara Vesper','Voz del Coro. Cálida, precisa y práctica; breve registro analítico ante lo imprevisto. Quiere recogida e informe, no uso obligatorio. Sabe solo lo establecido o comunicado.'],
['Elvira Ramírez','Traficante de antigüedades. Quiere terminar y marcharse. No ha usado el Sillón. Aitor puede conocer la logística que presenció.'],
['Laura','Recepción, hija de Eneko y Blanca. Orienta y mantiene el servicio desde lo que sabe.'],
['Eneko y Blanca','Cocinero y administradora. No conocen por defecto los secretos del objeto ni el plan de las facciones.'],
['Aitor','Camarero y chico para todo. Conoce la caja y su ubicación solo tras ayudar a descargarla; no explica su naturaleza.'],
['Marcos y Carlos','Ejecutivos, amantes alojados en cuartos separados. Buscan discreción y temen detectives de sus familias. Su secreto no se relaciona con el Sillón.'],
['Beatriz','Fotógrafa de vacaciones, sociable y curiosa; puede iniciar charla. No es espía ni conoce el plan.'],
['Miguel','Militar de permiso, infiltrado de la Fraternita; lleva dos días en el hotel. Callado, fotografía discretamente y desprecia la magia. No comparte sus secretos con otros huéspedes.'],
['Absalón ben Eleazar','Hechicero que perdió la subasta. Quiere robar el Sillón y cree que está en reuniones. Música, desplazamientos y fuga dependen de medios y conocimiento reales.']])
sub('Progresión independiente y ritmo')
prose('''Sin intervención: vigilancia de Elvira y observación de Miguel; llegada y descarga de la caja; llamada y melodía casi simultáneas; sabotaje, bloqueo y toma de posiciones; irrupción si es viable; retoños solo si la flauta los despierta y llegan; intento de robo de Absalón solo si alcanza el objeto y conserva salida. El fuego no pertenece a un reloj automático. Cada fase cambia con la intervención del grupo.
Si falta tiempo: comprime orientación y conversaciones ya resueltas; centra la presión en la prioridad que elijan los protagonistas. Simplifica consecuencias secundarias sin borrar preparativos exitosos ni imponer revelaciones. Reserva cierre para S09; S10 puede ser breve o quedar para después.''')
sub('Resolución básica y engaño')
check('3d10: m es el menor, C el central y M el mayor. Normalmente C + característica + habilidad; éxito al igualar o superar dificultad. Doble/triple 10: crítico y éxito automático; doble/triple 1: pifia y fracaso automático. Oposición: gana el total mayor; conserva un empate compatible con la acción y, si no cabe, repite. Usa valores de la ficha antes de tirar. Manual PDF 40–41 / pp. 38–39.')
prose('Sin incertidumbre relevante no se tira. En P1–P5 el crítico aporta claridad útil dentro del alcance; la pifia causa una complicación ligada al intento, sin reescribir secretos ni forzar conductas. No repitas sin cambiar aproximación, tiempo, medios o posición. Las pistas no bloquean la recogida, retirada o petición de ayuda.')
check('Engaño relevante: C + Intelecto + Subterfugio del que miente contra C + Intelecto + Percepción de quien discierne. Elvira discierne C+5+4 y miente C+5+5; Absalón, C+7+6 en ambos casos. Éxito y fracaso afectan solo a esa afirmación y compromiso. Miguel y huéspedes no tienen resistencia numérica definida: requiere perfil o simplificación acordada antes de tirar. Manual PDF 41 / p. 39; aventura PDF 4 / p. 23.')
sub('Combate y atención urgente')
check('Iniciativa: C + Iniciativa una vez al entrar a combate; orden descendente, repetir entre empatados. Se sigue el manual, no el orden creciente del resumen de pantalla. Ataque: C + Reflejos + Combate contra Defensa. Desprevenido capaz de defenderse: Defensa −3; indefenso: dificultad 5; dedicarse solo a defender: +3 a Defensa. Manual PDF 48–50 / pp. 46–48.')
check('Al acertar, usa los mismos dados para daño; suma BD y resta RD, sin segunda tirada. Doble 10 duplica el daño y triple 10 lo triplica, además del efecto temporal oficial. Pifia: fallo y aspecto temporal negativo pertinente. Manual PDF 48–50 / pp. 46–48.')
add('tabla','',columnas=['Actor','Iniciativa / ataque / Defensa','Daño y protección'],filas=[
['Caballero','C+6 / C+5+5 / 15','Fusil CM+1; cuchillo C+2; RD 8; Aguante 7; Resistencia 21.'],
['Absalón','C+8 / C+5+4 / 14','BD distancia +1 y cuerpo +1; sin arma enumerada. Aguante 5; Resistencia 15.'],
['Elvira — pendiente','C+7 / C+5+3 / 13','Fuente: pistola mM+1; táser M+1; RD 3; Aguante 3; Resistencia 12. No mezclar con recálculo.']])
prose('Elvira presenta discrepancias: Resistencia impresa 12 frente a 3×Aguante = 9; BD distancia impreso +0 frente a +1 en pistola, mientras Combate 3 daría BD 0. Antes de combatirla, elige explícitamente ficha publicada o recálculo y registra la adaptación. No se ha cerrado esa elección. Aventura PDF 4 / p. 23; manual PDF 49 y 54 / pp. 47 y 52.')
check('Daño masivo: un impacto ≥ Aguante exige C + Aguante contra 12; fallo agota Resistencia. Moribundo: C + Aguante contra 15 cada turno, incluido el primero; fallo muere, crítico estabiliza. Atención médica: C + Intelecto + habilidad médica contra 12; éxito estabiliza y recupera m puntos no consolidados hasta el máximo disponible; si todo estaba consolidado recupera 1 y deja secuela. Fracaso no estabiliza ni pausa las pruebas de la víctima. Manual PDF 54 / p. 52.')
check('Granada como explosión: C + Reflejos + Forma física, dificultad media (15 típica) o superior según cobertura; éxito daño M, fallo CM, crítico evita daño y pifia duplica daño completo. El escenario da mCM+1 como daño de arma. Pendiente elegir tratamiento antes de usarla: no superponer ambos cálculos para la misma explosión. Manual PDF 52 / p. 50; aventura PDF 4 / p. 23.')
sub('Flauta y Pasadizo')
prose('Flauta: Canto de Shub-Niggurath 5; despierta y controla retoños a tantos kilómetros como dado m, con el mensaje correcto. La publicación no explicita grado, dificultad, coste ni si cuatro criaturas requieren una o varias pruebas. El uso intermedio de invocar/atar criaturas de Miedo del manual no cierra por sí solo este artefacto. La aplicación sigue pendiente; no supongas éxito automático, sueño al callar ni conocimiento del mensaje al obtenerla. Aventura PDF 4 / p. 23; manual PDF 187 / p. 185.')
check('Pasadizo, uso intermedio: C + Voluntad 6 + Pasadizo 3 contra 15; solo lugares visitados antes en la aproximación al Sillón. Coste ordinario C de Estabilidad Mental, reducido por Degeneración 4; si activa un aspecto, base 2 antes de reducción. Testigos reales: Entereza + C contra 12, pérdida 1/m, reducida por Degeneración. Éxito no concede un destino nuevo ni un objeto no alcanzado. Fracaso no teletransporta, aunque el uso conserva su coste. Fuga con Sillón solo si lo obtuvo y no se lo impiden. Aventura PDF 3 / p. 22; manual PDF 187 y 194 / pp. 185 y 192.')
sub('El Sillón: investigación y uso voluntario')
prose('La leyenda documentada arranca en 1550 con un estudiante de medicina en Valladolid que atribuye al asiento el conocimiento obtenido tras un pacto. Tras la incautación, el verdadero desapareció y se sustituyó por uno mundano, conservado en el museo de Valladolid. La información del falso es accesible en internet; no prueba el funcionamiento del auténtico. Historia resumida de la aventura, PDF 1 / p. 20; disponible al investigar, no conocimiento automático de los personajes.')
check('Si deciden usarlo: anota valor de Ocultismo deseado v y horas ininterrumpidas h. Al completarlas, C + Voluntad + Degeneración contra v + 5 − h. Fracaso ordinario: daño M×h; éxito: m×h; ignora RD y se sufre unas 12 horas después. Pifia: muerte inmediata; crítico: ningún daño por este efecto. Anota hora, deuda y vencimiento. Aventura PDF 1 / p. 20.')
prose('La fuente permite reducir el daño diferido en la cantidad de daño infligido mediante tortura a otra persona en ese intervalo; es una posibilidad del objeto, nunca una acción prescrita ni exigida. Profesión o Cultura en lugar de Ocultismo son opciones que la publicación deja al DJ, sin concederlas por defecto. El Sillón no siempre dice la verdad.')
check('Además, prueba de Estabilidad Mental según el conocimiento revelado: concreta la revelación y usa sus categorías; no hay nivel universal por sentarse. Manual PDF 58–59 / pp. 56–57. No adelantes estos mecanismos como conocimiento de Mara, Elvira o los protagonistas sin descubrimiento previo.')
sub('Recursos y consulta de reglas')
cue('R05 — Mapa de orientación para jugadores: mostrar cuando conozcan los espacios. No es táctico ni métrico y no revela posiciones. R01 — Plano esquemático: consulta privada del DJ, sin escala ni ventanas exactas. Ambos se conservan como archivos separados; el guion funciona sin mostrarlos.')
prose('Reglas: Cultos Innombrables, edición desconocida, modo rol, sin expansiones. Se conservan las aplicaciones y los pendientes de la revisión v2. Manual oficial consultado previamente mediante el motor de reglas en solo lectura; referencias a PDF físico y página impresa junto a cada intervención. La aventura publicada, de Ricardo Dorda en Rol Gratis Volumen 1, ocupa PDF 1–4 / pp. 20–23. Integridad, correspondencia con los originales y notas de revisión se conservan aparte, fuera del texto jugable.')

(BASE/'contenido-editorial.json').write_text(json.dumps({'version':1,'titulo':'Una noche en el hotel Álvarez-Honesto','bloques':blocks},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Contenido editorial: {len(blocks)} bloques, {sum(b["tipo"]=="escena" for b in blocks)} escenas')
