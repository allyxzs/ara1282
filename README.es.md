![Demo de ARA 1282](assets/demo.gif)

# ARA 1282 — Panel de Reuniones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> **Mira a dónde se va la semana.** Horas, costo y metas de reuniones por equipo — solo en tu máquina.

Parte de la familia ARA (12xx — Trabajo, Negocios y Producción). Un panel
local y privado que convierte registros de reuniones en números accionables:
persona-horas por equipo y semana, costo estimado, porcentaje de la meta
semanal, equipos por encima de la meta, tendencia entre semanas, ranking de
equipos y promedio por reunión.

## Qué hace

- Entrada: meta semanal (persona-horas por equipo) y registros con `team`,
  `week`, `meetings` y `total_hours` o `duration_hours` × `participants`.
  Opcionales: `people` (horas por persona) y `hourly_cost` (costo estimado).
- Calcula horas totales y por persona, costo estimado, % de la meta por
  equipo/semana y en total, equipo-semanas por encima de la meta, tendencia
  entre la primera y la última semana, ranking de equipos y promedio de
  persona-horas por reunión.
- Interfaz web en **inglés, portugués y español** (selector, preferencia
  guardada, inglés por defecto): panel héroe con el número grande de horas
  en reuniones, tarjetas de indicadores, barras cian neón por equipo/semana
  contra la línea de la meta y el ranking.
- Panel oscuro premium glass/neón, cero dependencias, solo biblioteca
  estándar de Python, escucha únicamente en `127.0.0.1:12820`.

## Demo (determinista, datos ficticios, 2026-12-17)

```console
$ ./bin/ara1282 demo --lang es
ARA 1282 — Panel de Reuniones (demo, 2026-12-17)
- Platform     2026-W50   16 reuniones    58.0 h   145.0% meta  costo   4930.00  ⚠ sobre la meta
- Product      2026-W50   12 reuniones    48.0 h   120.0% meta  costo   3840.00  ⚠ sobre la meta
- Design       2026-W50    9 reuniones    33.8 h    84.4% meta  costo   2362.50
- Support      2026-W50   10 reuniones    30.0 h    75.0% meta  costo   1650.00
- Platform     2026-W51   13 reuniones    44.0 h   110.0% meta  costo   3740.00  ⚠ sobre la meta
- Product      2026-W51   11 reuniones    41.2 h   103.1% meta  costo   3300.00  ⚠ sobre la meta
- Support      2026-W51    9 reuniones    27.0 h    67.5% meta  costo   1485.00
- Design       2026-W51    8 reuniones    24.0 h    60.0% meta  costo   1680.00
306.0 h · 88 reuniones · costo 22987.50 · 95.6% meta · promedio/reunión 3.48 h · tendencia -19.7%
ranking: Platform 102.0h, Product 89.2h, Design 57.8h, Support 57.0h
```

![captura](assets/print.png)

![gráfico](assets/grafico.svg)

## Cómo ejecutar

```bash
./bin/ara1282 demo --lang es            # demo ficticia (--lang en|pt|es)
./bin/ara1282 panel ejemplo/reunioes.json
./bin/ara1282 grafico assets/grafico.svg
./bin/ara1282 serve                     # http://127.0.0.1:12820
./bin/ara1282 --version
make test                               # suite unittest
make check                              # pruebas + diff del gráfico + demo + ejemplo
```

Requiere Python 3.10+. Ningún paquete que instalar.

## API

| Ruta | Descripción |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1282", "porta": 12820}` |
| `GET /api/demo` | Demo ficticia analizada |
| `GET /api/demo-input` | JSON bruto de la demo (usado por la página) |
| `POST /api/panel` | Cuerpo: `{"goal_hours_per_week": 40, "records": [...]}` → análisis completo |

## Pruebas

13 pruebas `unittest`: núcleo (totales, duración×participantes, costo, % de
la meta, sobre la meta, ranking, tendencia, entradas inválidas), gráfico
determinista igual a `assets/grafico.svg`, interfaz trilingüe (tres
diccionarios i18n con claves idénticas, selector, localStorage, inglés por
defecto), los tres README enlazándose entre sí y el archivo de ejemplo.

## Privacidad

Todo funciona localmente. El servidor escucha únicamente en
`127.0.0.1:12820`, no hace peticiones externas, no tiene telemetría y no
almacena nada: tus datos de reuniones nunca salen de la máquina.

## Límites honestos

- Las horas son **persona-horas**: una reunión de 1 h con 6 personas cuenta
  6 h. Si tu fuente ya reporta horas transcurridas, convierte antes.
- El costo es una estimación simple (persona-horas × costo por hora promedio
  que indiques); ignora impuestos, gastos generales y cambio de contexto.
- La meta es un número único por equipo/semana; metas distintas por equipo
  aún no están soportadas.
- Analiza los registros que le entregues — no se conecta a ningún calendario.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
