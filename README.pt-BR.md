![Demo do ARA 1282](assets/demo.gif)

# ARA 1282 — Painel de Reuniões

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> **Veja para onde a semana vai.** Horas, custo e metas de reuniões por equipe — só na sua máquina.

Parte da família ARA (12xx — Trabalho, Negócios & Produção). Um painel local
e privado que transforma registros de reuniões em números acionáveis:
pessoa-horas por equipe e semana, custo estimado, percentual da meta semanal,
equipes acima da meta, tendência entre semanas, ranking de equipes e média
por reunião.

## O que faz

- Entrada: meta semanal (pessoa-horas por equipe) e registros com `team`,
  `week`, `meetings` e `total_hours` ou `duration_hours` × `participants`.
  Opcionais: `people` (horas por pessoa) e `hourly_cost` (custo estimado).
- Calcula horas totais e por pessoa, custo estimado, % da meta por
  equipe/semana e no total, equipe-semanas acima da meta, tendência entre a
  primeira e a última semana, ranking de equipes e média de pessoa-horas
  por reunião.
- Interface web em **inglês, português e espanhol** (seletor, preferência
  salva, inglês como padrão): painel-herói com o número grande de horas em
  reunião, cartões de indicadores, barras ciano neon por equipe/semana contra
  a linha da meta e o ranking.
- Dashboard escuro premium glass/neon, zero dependências, só biblioteca
  padrão do Python, escuta apenas em `127.0.0.1:12820`.

## Demo (determinística, dados fictícios, 2026-12-17)

```console
$ ./bin/ara1282 demo --lang pt
ARA 1282 — Painel de Reuniões (demo, 2026-12-17)
- Platform     2026-W50   16 reuniões    58.0 h   145.0% meta  custo   4930.00  ⚠ acima da meta
- Product      2026-W50   12 reuniões    48.0 h   120.0% meta  custo   3840.00  ⚠ acima da meta
- Design       2026-W50    9 reuniões    33.8 h    84.4% meta  custo   2362.50
- Support      2026-W50   10 reuniões    30.0 h    75.0% meta  custo   1650.00
- Platform     2026-W51   13 reuniões    44.0 h   110.0% meta  custo   3740.00  ⚠ acima da meta
- Product      2026-W51   11 reuniões    41.2 h   103.1% meta  custo   3300.00  ⚠ acima da meta
- Support      2026-W51    9 reuniões    27.0 h    67.5% meta  custo   1485.00
- Design       2026-W51    8 reuniões    24.0 h    60.0% meta  custo   1680.00
306.0 h · 88 reuniões · custo 22987.50 · 95.6% meta · média/reunião 3.48 h · tendência -19.7%
ranking: Platform 102.0h, Product 89.2h, Design 57.8h, Support 57.0h
```

![print](assets/print.png)

![gráfico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1282 demo --lang pt            # demo fictícia (--lang en|pt|es)
./bin/ara1282 panel exemplo/reunioes.json
./bin/ara1282 grafico assets/grafico.svg
./bin/ara1282 serve                     # http://127.0.0.1:12820
./bin/ara1282 --version
make test                               # suíte unittest
make check                              # testes + diff do gráfico + demo + exemplo
```

Requer Python 3.10+. Nenhum pacote para instalar.

## API

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1282", "porta": 12820}` |
| `GET /api/demo` | Demo fictícia analisada |
| `GET /api/demo-input` | JSON bruto da demo (usado pela página) |
| `POST /api/panel` | Corpo: `{"goal_hours_per_week": 40, "records": [...]}` → análise completa |

## Testes

13 testes `unittest`: núcleo (totais, duração×participantes, custo, % da
meta, acima da meta, ranking, tendência, entradas inválidas), gráfico
determinístico igual a `assets/grafico.svg`, interface trilíngue (três
dicionários i18n com chaves idênticas, seletor, localStorage, inglês padrão),
os três READMEs se linkando e o arquivo de exemplo.

## Privacidade

Tudo roda localmente. O servidor escuta apenas em `127.0.0.1:12820`, não faz
requisições externas, não tem telemetria e não armazena nada: seus dados de
reuniões nunca saem da máquina.

## Limites honestos

- As horas são **pessoa-horas**: uma reunião de 1 h com 6 pessoas conta 6 h.
  Se a sua fonte já reporta horas decorridas, converta antes de alimentar.
- O custo é uma estimativa simples (pessoa-horas × custo-hora médio que você
  informar); ignora impostos, overhead e troca de contexto.
- A meta é um número único por equipe/semana; metas diferentes por equipe
  ainda não são suportadas.
- Ele analisa os registros que você entrega — não conecta em nenhum calendário.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
