"""Preserve v1 and apply Ivan's requested darker character direction."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[5]
current = BASE / "personaje.json"
archive = BASE / "personaje-v1.json"
if archive.exists():
    raise SystemExit("La revisión v1 ya está archivada; revisar antes de repetir esta operación.")
snapshot = json.loads(subprocess.run(
    [sys.executable, "-X", "utf8", "-B", "tools/characters.py", "references"],
    cwd=ROOT, capture_output=True, encoding="utf-8", check=True,
).stdout)
old_bytes = current.read_bytes()
data = json.loads(old_bytes)
assert data["rules_engine"]["source_sha256"] == snapshot["rules_engine"]["source_sha256"]
archive.write_bytes(old_bytes)
(BASE / "evidencia/referencias-vivas-v2.json").write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
correction = (BASE / "correccion-original-v2.md").read_bytes()
data["revision"] = 2
data["concept"]["explicit_requests"].append("Iván pide una versión más oscura que transmita el horror de su locura, porque la primera propuesta resulta insuficiente.")
data["concept"]["interpretations"] = [
    "La locura debe constituir el núcleo del horror del personaje: una convicción invasiva sobre cuerpos y mecanismos, con lenguaje y conductas inquietantes.",
    "Se conserva el concepto de ingeniera y su capacidad efectiva de combate; el nombre sigue sin asignar.",
    "Pertenecer al Coro no determina rango, recursos, iniciación ni conocimientos concretos.",
    "La petición autoriza profundizar la oscuridad; la biografía concreta y la naturaleza de lo que percibe siguen propuestas, sin convertirlo en una revelación objetiva del mundo.",
]
data["concept"]["new_proposals"] = [
    "Cree que los cuerpos son máquinas mal ensambladas y que el dolor señala piezas que deberían sustituirse.",
    "Percibe un tic irregular en el silencio y teme que proceda de su propio cuerpo; no se establece una causa sobrenatural ni se le concede información verdadera mediante ese ruido.",
    "Dibuja despieces de personas y estudia dónde interrumpir su movimiento; combate con precisión y sin alardes.",
    "La Corrección es el nombre de un proyecto obsesivo en sus cuadernos, no una máquina funcional ni un artefacto concedido.",
    "Reformular rasgos, nombres de habilidades, cuatro hitos, cita, complicación y conducta; conservar las puntuaciones de v1.",
    "Su horror incluye reconocer que sus seres queridos están empezando a parecerle conjuntos de piezas. No se fija que haya operado, mutilado o asesinado a nadie.",
]
data["concept"]["clarification_questions"] = [
    "Revisar con Natalia e Iván esta convicción, sus manifestaciones y el grado de horror corporal que quieren representar.",
    "Revisar los cuatro hitos, los nombres como aspectos y la complicación propuestos.",
    "Acordar qué diagramas justifican Ocultismo 1; la obsesión y el tic no otorgan conocimientos verdaderos por sí mismos.",
    "Revisar equipo, alcance profesional y relación individual con el Coro antes de jugar.",
]
n = data["narrative"]
n["appearance"] = "Propuesta: ropa de taller escrupulosamente limpia, uñas oscuras de grasa que no logra quitarse y herramientas envueltas por separado. Mientras escucha a alguien, sigue con la mirada sus articulaciones. A veces apoya dos dedos en su propia muñeca y espera; no parece estar contando el pulso. Edad y aspecto físico por decidir."
n["public_background"] = (
    "BORRADOR v2. Se formó en ingeniería mecánica y trabajó reparando maquinaria industrial. "
    "Ahora está convencida de que un organismo es un mecanismo que alguien ensambló mal. "
    "Para ella, el dolor señala una pieza defectuosa; una voz quebrada, una vibración fuera de tolerancia. "
    "No lo dice para provocar. Le parece una explicación precisa y cada vez le cuesta más entender las objeciones. "
    "En el silencio percibe un tic irregular que no consigue localizar. A veces comprueba que las máquinas están apagadas y sigue oyéndolo. "
    "Ha empezado a temer que el ruido venga de dentro.\n\n"
    "Sus cuadernos mezclan mecanismos con despieces de cuerpos. Junto a los dibujos de personas conocidas aparecen dos columnas: "
    "«conservar» y «sustituir». En el dibujo que hizo de sí misma apenas queda nada en la primera. "
    "Llama La Corrección a un proyecto inconcluso que nunca explica entero. Cuando alguien expresa dolor, "
    "su primer impulso es acercarse con la serenidad de quien ya sabe qué pieza falla. "
    "Todavía entiende por qué los demás retroceden. Le aterra que un día esa reacción deje de tener sentido para ella.\n\n"
    "Lleva años entrenando defensa personal y conoce el peso y el alcance de sus herramientas. "
    "En combate busca apoyos, articulaciones y el punto que hace ceder al contrario; después puede quedarse mirando el movimiento que ha detenido. "
    "Pertenece a El Coro de la Última Escena para la partida del hotel. Su antigüedad y vínculos individuales siguen abiertos."
)
n["motivations"] = [
    "Propuesta: localizar y acallar el tic antes de que su propio cuerpo le resulte completamente ajeno.",
    "Propuesta: terminar La Corrección para demostrar que el sufrimiento puede eliminarse sustituyendo lo que falla.",
    "Propuesta: conservar a sus compañeros tal como son, aunque su obsesión insiste en mostrarle cómo podrían funcionar mejor.",
]
n["personality"] = [
    "Propuesta: explica cosas atroces con un tono bajo, paciente y casi consolador.",
    "Propuesta: evita palabras como herida o mutilación y habla de desgaste, ajustes y sustituciones.",
    "Propuesta: cuando una persona se mueve, estudia el mecanismo; cuando permanece inmóvil, espera que algo vuelva a ponerse en marcha.",
    "Propuesta: a veces dice «eso no debería moverse así» y tarda demasiado en aclarar a qué se refiere.",
]
n["relationships"] = [
    "El Coro de la Última Escena es su culto confirmado; no se atribuye al Coro el origen ni la aprobación de La Corrección.",
    "Propuesta: sus compañeros son personas a las que quiere conservar y a quienes todavía escucha cuando le piden que deje las herramientas.",
    "Propuesta opcional: una antigua colega dejó de visitarla después de encontrar su propio despiece entre los planos; sin nombre, denuncia ni consecuencias fijadas.",
]
n["fears"] = [
    "Propuesta: que el tic sea el sonido de algo que está aprendiendo a moverse dentro de ella.",
    "Propuesta: descubrir que también ha empezado a considerar sustituible aquello que hace reconocible a una persona.",
    "Propuesta: sentir alivio, en lugar de horror, la primera vez que alguien le pida que lo repare.",
]
n["roleplay_tips"] = [
    "Habla despacio y con precisión; deja una pausa incómoda antes de decir a qué cuerpo o mecanismo te refieres.",
    "Escucha el silencio después de apagar una máquina. Si alguien pregunta qué ocurre, responde: «Sigue».",
    "Ante alguien herido, ofrece ayuda con sinceridad, pero pregunta «¿desde cuándo te falla?» en lugar de «¿te duele?».",
    "En combate, describe la búsqueda de un apoyo o una articulación y el silencio posterior; no hace falta recrearse en heridas.",
    "Cuando un compañero te pide que pares, puedes cerrar la bolsa de herramientas con esfuerzo y pedirle que siga hablándote.",
    "Natalia decide cuándo cede a una tentación o se resiste. La obsesión puede causar un revés, una demora o una revelación incómoda sin imponer agresiones contra compañeros.",
]
n["player_equipment"] = [
    "Propuesta para revisión del DJ: bolsa de herramientas mecánicas corrientes, multímetro, linterna, guantes y gafas de trabajo.",
    "Propuesta: cada herramienta va envuelta por separado y ocupa una posición numerada; una funda vacía lleva la etiqueta «cuando haga falta».",
    "Propuesta: cuaderno de La Corrección, con planos, despieces y anotaciones sobre cuerpos. Su contenido expresa la obsesión y no concede saber médico ni diseños sobrenaturales funcionales.",
    "El DJ debe resolver el uso de herramientas como armas; no se concede protección, daño de arma ni bonificación de prototipos automáticamente.",
]
n["player_text"] = [
    "BORRADOR v2: revisión oscura solicitada por Iván. Nombre sin asignar; pertenencia al Coro confirmada. La biografía concreta sigue propuesta.",
    "Conserva las puntuaciones de v1: Combate 7, Ingeniería mecánica 7, Defensa 18, Iniciativa 9 y Resistencia máxima 18.",
    "La habilidad de Combate sirve con armas o sin ellas. Golpear las articulaciones es su aspecto específico; no permite desmembrar ni incapacitar automáticamente.",
    "La convicción sobre los cuerpos, el tic y La Corrección no acreditan una verdad sobrenatural ni conceden poderes. Ocultismo 1 conserva una fuente documental pendiente de acordar.",
    "Su Estabilidad Mental máxima sigue siendo 18 y su Degeneración 0. La oscuridad del retrato no añade daño mental ni modifica esas puntuaciones.",
]
n["pressure_notes"] = [
    "Cuanto más dolor hay alrededor, más persuasiva le resulta la idea de que todo podría resolverse mediante una corrección mecánica.",
    "Puede contener una amenaza con competencia y después necesitar que alguien le recuerde que ya ha terminado.",
    "Puede apartarse, guardar una herramienta o pedir compañía para resistirse; ni sus emociones ni una agresión se deciden automáticamente por la etiqueta de locura.",
]
n["gm_only"] = [
    "Iván pidió horror más oscuro. Esta revisión propone alienación corporal, convicción invasiva y amenaza de despersonalización; no diagnostica un trastorno real ni explica la violencia mediante uno.",
    "No se establece que haya mutilado, operado o matado a nadie. Los cuadernos son inquietantes por lo que proponen y por su progresión, no prueba de crímenes pasados.",
    "El tic es una percepción propuesta del personaje. Su origen se mantiene indeterminado: no introducir una criatura, implante, dios o revelación verdadera sin otro acuerdo.",
    "La Corrección es un proyecto personal inconcluso. No la conviertas en artefacto del Coro ni en solución mecánica disponible.",
    "Separar los diagramas de Ocultismo 1 de los despieces obsesivos. Solo el conocimiento documentado y acordado es verdadero; el resto no resuelve misterios ni identifica seres.",
    "Interpretación de baja intensidad: planos, silencios y vocabulario. Intensidad mayor: tentación de corregir su propio cuerpo y dificultad para reconocer a sus compañeros como personas. No fijar una lesión o un acto sin elección de Natalia.",
    "No constan límites concretos de Natalia o de la mesa para horror corporal. La propuesta permite dejar los detalles físicos fuera de escena y pausar o cambiar de intensidad cuando lo pidan.",
    "La complicación puede causar una demora, que revele sus dibujos o que insista en una intervención inoportuna. No obliga a atacar a un PJ ni anula la decisión de retirarse.",
    "Se conserva la aportación de combate del grupo y las restricciones de equipo de v1. No se revela información privada del hotel ni se actualiza canon.",
]
m = data["mechanics"]
m["characteristic_aspects"] = {
    "fortaleza": "No suelta hasta que cede",
    "reflejos": "Precisión de instrumental",
    "voluntad": "El ruido no la deja pensar",
    "intelecto": "Todo tiene un despiece",
}
m["milestones"] = [
    "Se tituló en ingeniería y reparó maquinaria industrial durante años.",
    "Entrenó defensa personal hasta ejecutar los golpes sin vacilar.",
    "Empezó a dibujar despieces de personas entre sus planos de máquinas.",
    "Dejó su empleo para trabajar a solas en un proyecto: La Corrección.",
]
renames = {
    "Pelea con herramientas": ("Golpear las articulaciones", "Combate 7 conservado. Busca apoyos y articulaciones con entrenamiento práctico; no concede pericia médica ni incapacitación automática."),
    "Entusiasmo contagioso": ("Hablar sin inmutarse", "Interacción 3 conservada: expresión serena y perturbadora. No impone miedo ni concede una capacidad sobrenatural."),
    "Disimular una chapuza": ("Ocultar lo que está haciendo", "Subterfugio 2 conservado: intenta esconder sus cuadernos y preparativos, pero no es una buena mentirosa."),
    "Notas sobre lo imposible": ("Diagramas de lo imposible", "Ocultismo 1 conservado: rudimentos verdaderos de una fuente documental por acordar. Su convicción sobre cuerpos y máquinas no se convierte en verdad por este nombre."),
}
for skill in m["skills"]:
    if skill["name"] in renames:
        skill["name"], skill["narrative_reason"] = renames[skill["name"]]
m["quote"] = "No te muevas. Todavía puedo arreglarte."
m["complication"] = "Ve averías donde los demás ven personas."
assert m["characteristics"] == json.loads(old_bytes)["mechanics"]["characteristics"]
assert m["derived"] == json.loads(old_bytes)["mechanics"]["derived"]
assert [s["score"] for s in m["skills"]] == [s["score"] for s in json.loads(old_bytes)["mechanics"]["skills"]]
data["rules_engine"] = snapshot["rules_engine"]
for ref in data["rules_references"]:
    ref["engine_revision"] = snapshot["rules_engine"]["revision"]
    ref["manifest_sha256"] = snapshot["rules_engine"]["manifest_sha256"]
for decision in data["decisions"]:
    if decision["id"] == "engineer-build-v1":
        decision["superseded_by"] = "engineer-horror-v2"
data["decisions"].append({
    "id": "engineer-horror-v2", "status": "proposed",
    "source": "correccion-original-v2.md: petición expresa de Iván de intensificar el horror",
    "decision": "Sustituir el retrato excéntrico por una obsesión invasiva de reparación corporal; reformular texto y aspectos sin redistribuir puntos ni conceder poderes, heridas, crímenes o hechos de campaña.",
})
data["dependencies"].extend([
    {"path": "personaje-v1.json", "kind": "previous_revision", "sha256": hashlib.sha256(old_bytes).hexdigest()},
    {"path": "correccion-original-v2.md", "kind": "user_correction", "sha256": hashlib.sha256(correction).hexdigest()},
])
data["document_revisions"].append({"version": 2, "date": "2026-12-09", "reason": "Horror de la locura solicitado por Iván", "previous_record": "personaje-v1.json", "pdf": "ficha-cultos-v2.pdf", "status": "draft_for_review"})
current.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Revisión v1 conservada; registro v2 creado sin cambiar puntuaciones.")
