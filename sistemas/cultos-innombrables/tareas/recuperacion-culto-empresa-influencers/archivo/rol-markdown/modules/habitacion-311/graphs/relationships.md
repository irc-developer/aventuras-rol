# Relaciones

**Procedencia: DERIVED · estado: reviewed · confianza: media.**

```mermaid
flowchart LR
  coro[faction-coro-ultima-escena] -->|envía la célula de PJ| arrival[h311-arrival]
  mara[npc-mara-vesper] -->|briefing y seguimiento| metaplot[h311-metatrama-coro]
  metaplot -->|da motivo adicional| arrival
  metaplot -->|observa| room[h311-open-room-311]
  metaplot -->|reinterpreta las consecuencias| resolution[h311-resolution]
  burke[h311-connor-burke] -->|usa como pantalla| newmann[h311-milo-newmann]
  burke -->|invocó| seed[h311-seed-shub-niggurath]
  burke -->|traicionó| ann[h311-ann-marie-speier]
  seed -->|contamina| forest[h311-location-forestmouth]
  seed -->|controla| degens[h311-degenerate-investigators]
  ann -->|guarda| japa[Japa Yaxap]
  laura[h311-laura-mansie] -->|sobrevivió a| hotel[h311-black-pines]
  gul[h311-venerable-gul] -->|interrogó| laura
  gul -->|señala| melanie[h311-melanie-young]
  melanie -->|custodia sin saberlo| pommel[h311-clue-pommel]
  youth[h311-black-pines-vagabonds] -->|ocupa| camp[h311-holy-camp-sawmill]
```

Las aristas de hechos publicados se mezclan con relaciones inferidas sólo en este diagrama; los perfiles enlazados y sus fuentes son la representación primaria.
