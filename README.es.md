# ARA 1302 · Archivo de Historia Local

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="190" alt="ARA 1302 logo">

> Preserva registros locales y sus metadatos antes de que se borren.

Parte de la familia ARA (13xx · Cultura, Memoria y Futuro). ARA 1302 · Arquivo de História Local — preserva registros e metadados de história local (família ARA 13xx)

## Qué hace

Audita una colección de historia local: completitud de metadatos por registro, riesgo de preservación por edad, estado y digitalización, cola de prioridades de rescate, detección de duplicados y cobertura por década y tipo — con checksum estable por registro.

La interfaz (oscura, única de este agente):

![print](assets/print.png)

## Demo (sin conexión, ficticia, determinista)

```console
$ ./bin/ara1302 demo
{
  "collection": "Vila Aurora archive (fictional)",
  "referenceYear": 2026,
  "records": 8,
  "digitized": 3,
  "digitizedPct": 38,
  "metadataCompletenessPct": 92,
  "averageRisk": 47,
  "urgent": [
    "LT-014"
  ],
  "priorityQueue": [
    {
      "id": "LT-014",
      "title": "Letter from the front",
      "year": 1917,
      "type": "letter",
      "condition": "poor",
      "digitized": false,
      "completenessPct": 100,
      "riskScore": 75,
      "checksum": "3dfb6266d102f16f"
    },
    {
      "id": "OR-009",
      "title": "Oral history: ferry keeper",
      "year": 1984,
      "type": "audio",
      "condition": "poor",
      "digitized": false,
      "completenessPct": 100,
      "riskScore": 66,
      "checksum": "c84b52bfd4957f23"
    },
    {
      "id": "PH-001",
      "title": "Mill workers group photo",
      "year": 1912,
      "type": "photo",
      "condition": "fragile",
      "digitized": false,
      "completenessPct": 100,
      "riskScore": 64,
      "checksum": "30be6fdb4f234f1c"
    },
    {
      "id": "DC-031",
      "title": "Railway union minute book",
      "year": 1933,
      "type": "document",
      "condition": "fragile",
      "digitized": false,
      "completenessPct": 100,
      "riskScore": 62,
      "checksum": "1b0c0b9757b64c19"
    },
    {
      "id": "PH-003",
      "title": "Market square postcard",
      "year": 1928,
      "type": "photo",
      "condition": "good",
      "digitized": false,
      "completenessPct": 38,
      "riskScore": 35,
      "checksum": "a9a7532b711f85b8"
    },
    {
      "id": "MP-003",
      "title": "Town plan",
      "year": 1890,
      "type": "map",
      "condition": "fair",
      "digitized": true,
      "completenessPct": 100,
      "riskScore": 31,
      "checksum": "338a4e73b69379c0"
    },
    {
      "id": "NW-220",
      "title": "Gazeta do Rio, first issue",
      "year": 1901,
      "type": "newspaper",
      "condition": "fair",
      "digitized": true,
      "completenessPct": 100,
      "riskScore": 29,
      "checksum": "c880d350a31b220c"
    },
    {
      "id": "PH-002",
      "title": "Market square postcard",
      "year": 1928,
      "type": "photo",
      "condition": "good",
      "digitized": true,
      "completenessPct": 100,
      "riskScore": 15,
      "checksum": "02ba9bcc7b395ee4"
    }
  ],
  "duplicates": [
    {
      "title": "Market square postcard",
      "year": 1928,
      "ids": [
        "PH-002",
        "PH-003"
      ]
    }
  ],
  "byDecade": {
    "1890s": 1,
    "1900s": 1,
    "1910s": 2,
    "1920s": 2,
    "1930s": 1,
    "1980s": 1
  },
  "byType": {
    "audio": 1,
    "document": 1,
    "letter": 1,
    "map": 1,
    "newspaper": 1,
    "photo": 3
  },
  "recommendations": [
    "digitise-and-stabilise-urgent-first",
    "review-possible-duplicates",
    "complete-missing-metadata",
    "plan-digitisation-backlog"
  ]
}
```

Gráfico generado por la propia herramienta (comando `grafico`, determinista byte a byte):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

Solo necesita la toolchain estándar indicada en el Makefile. Después:

```console
make check
./bin/ara1302 demo
./bin/ara1302 audit exemplo/registros.json
./bin/ara1302 serve   # http://127.0.0.1:13020
```

Python 3.10+, standard library only.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | Salud del servicio → `{"ok":true,"agente":"ara1302","porta":13020}` |
| `GET /api/demo` | Entrada + resultado de la demo |
| `POST /api/audit` | Ejecuta el análisis principal con tu JSON |

## Pruebas

```console
python3 -m unittest discover -s tests -v
```

Cubre el núcleo, la página trilingüe (mismas claves i18n en EN/PT/ES, selector, preferencia guardada, inglés por defecto) y estos tres README.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:13020`, usa solo la biblioteca estándar (cero dependencias), sin cuenta, sin telemetría, sin red externa, sin CDN. Tus datos nunca salen de esta máquina.

## Límites honestos

Límites honestos: la nota de riesgo es una heurística de triaje sobre los metadatos que aportas, no una evaluación de conservación. Los originales frágiles necesitan un archivista/conservador profesional; los checksums aquí identifican registros, no hacen copias. Los registros de la demo son ficticios.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
