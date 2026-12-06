# Aventuras de rol

Espacio local para comprender, preparar, conectar y registrar aventuras de rol. La primera integración narrativa es Cultos Innombrables; las reglas se consultan en `gameboard-rules-engine`, que permanece fuera de este repositorio y en solo lectura.

## Inicio rápido

Requiere Python 3.10+. Usa módulos de la biblioteca estándar. Para leer PDF se requiere PyMuPDF en el intérprete seleccionado.

```powershell
python -B tools/rpg.py doctor
python -B tools/rpg.py rules search "puntos dramáticos" --limit 4
python -B tools/rpg.py sources import "C:\ruta\aventura.pdf" --system cultos-innombrables
python -B tools/rpg.py world validate
```

Configura `AVENTURAS_ENGINE_ROOT` con la ruta del motor o guarda `engine_root` y, opcionalmente, `python` en `.local/config.json` (usa `config/local.example.json` como guía). El proceso invoca la CLI mediante argumentos, UTF-8 y límites explícitos. Las búsquedas y lecturas son de solo lectura; el puente no expone rebuild, importaciones ni exportaciones del motor.

## Flujos

- Incorpora PDF originales en `sistemas/<sistema>/fuentes/originales`, con hash y extracción por página. No sobrescribas originales ni sus versiones.
- Registra aventuras y escenas desde `plantillas/`; vincula pistas con dependencias declaradas.
- Para conexiones entre aventura y campaña, el Director coordina el perfil `arquitecto-integracion-narrativa` con las skills `integrar-aventura-metatrama` y `validar-organicidad-narrativa`. Guarda cada conversación en la ruta de tarea con `plantillas/integracion-narrativa.md`; la exploración no modifica aventura ni canon.
- Guarda entidades y afirmaciones por campaña. Usa `world propose`, `world approve` y `world validate` para mantener cambios revisables.
- Guarda notas de sesión textuales en `sessions/<id>/notes.md`; `session process` genera una crónica borrador y un lote de afirmaciones. No aplica ese lote al mundo.
- Registra activos antes de incluirlos; `export players` toma solo rutas Markdown permitidas, crea una copia, busca referencias privadas y registra un manifiesto de entrega.
- Para crear personajes desde conceptos, consulta [docs/GENERACION_PERSONAJES.md](docs/GENERACION_PERSONAJES.md), el skill `crear-personaje` y los comandos `python -B tools/characters.py`. El flujo conserva el concepto, cita reglas y separa vistas privadas y de jugador.
- `audit` valida relaciones, hashes, dependencias, referencias, estados y plantillas.

Los documentos `PROPUESTA_ARQUITECTURA_Y_DESARROLLO.md` y `docs/` describen arquitectura y procedimientos. Las plantillas son modelos para una tarea, no una aventura real. Nunca guardes PDFs comerciales, credenciales o rutas privadas en Git.

El catálogo y las fichas del escenario sí se versionan. Los PDF y transcripciones completas bajo las carpetas `fuentes/originales/` y `fuentes/extracciones/` se excluyen deliberadamente de Git por su contenido y tamaño. El original en esta máquina sigue guardado y su hash queda en el catálogo. Conserva una copia privada independiente y verifica su hash antes de restaurar; Git por sí solo no respalda esos binarios.

Los seis archivos de `.agents/roles/` describen perfiles de trabajo para usarlos como guía al invocar un agente; no se han instalado como agentes ejecutables del host. Los 26 skills locales son instrucciones modulares reutilizables.
