# ARA 1302 · Arquivo de História Local

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="190" alt="ARA 1302 logo">

> Preserve registros locais e seus metadados antes que se apaguem.

Parte da família ARA (13xx · Cultura, Memória & Futuro). ARA 1302 · Arquivo de História Local — preserva registros e metadados de história local (família ARA 13xx)

## O que faz

Audita um acervo de história local: completude de metadados por registro, risco de preservação por idade, estado e digitalização, fila de prioridades para resgate, detecção de duplicados e cobertura por década e tipo — com checksum estável por registro.

A interface (escura, única deste agente):

![print](assets/print.png)

## Demo (offline, fictícia, determinística)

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

Gráfico gerado pela própria ferramenta (comando `grafico`, determinístico byte a byte):

![grafico](assets/grafico.svg)

## Como rodar

Só precisa da toolchain padrão listada no Makefile. Depois:

```console
make check
./bin/ara1302 demo
./bin/ara1302 audit exemplo/registros.json
./bin/ara1302 serve   # http://127.0.0.1:13020
```

Python 3.10+, standard library only.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | Saúde do serviço → `{"ok":true,"agente":"ara1302","porta":13020}` |
| `GET /api/demo` | Entrada + resultado da demo |
| `POST /api/audit` | Executa a análise principal no seu JSON |

## Testes

```console
python3 -m unittest discover -s tests -v
```

Cobre o núcleo, a página trilíngue (mesmas chaves i18n em EN/PT/ES, seletor, preferência salva, inglês padrão) e estes três READMEs.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:13020`, usa só a biblioteca padrão (zero dependências), sem conta, sem telemetria, sem rede externa, sem CDN. Seus dados nunca saem desta máquina.

## Limites honestos

Limites honestos: a nota de risco é uma heurística de triagem sobre os metadados que você fornece, não uma avaliação de conservação. Originais frágeis precisam de arquivista/conservador profissional; os checksums aqui identificam registros, não fazem backup. Os registros da demo são fictícios.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
