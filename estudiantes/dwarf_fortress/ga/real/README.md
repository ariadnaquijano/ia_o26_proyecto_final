# El agente GA en el Dwarf Fortress real

`agente_ga_real.py` conecta a [`../agente_ga_multi.py`](../agente_ga_multi.py) con capturas reales de DFHack. El agente y su genoma no cambian. Responde a las recomendaciones para el GA de `real_game/evidence/findings.md` (PR #14).

**Estado: probado solo sin el juego abierto**, con una captura real guardada, con el simulador y con un DFHack de mentira. La consulta `LUA_EXTRA` nunca se ha ejecutado en una partida. Aquí no hay ningún resultado de supervivencia en el juego real.

## Probarlo sin el juego

Desde `estudiantes/dwarf_fortress/`:

```bash
python3 ga/real/agente_ga_real.py                # qué decide con la captura de ejemplo
python3 ga/real/agente_ga_real.py captura.json   # con otra captura de dwarf_sim.real_probe
python3 ga/real/prueba_real.py                   # pruebas (segundos)
```

Con la captura real (7 enanos, 60 bebidas, 15 barriles ocupados y ningún taller), y contando 0 maderas porque pueden estar en la carreta, pide talar 3 árboles (dos talleres y un barril), 8 parcelas y 1 de piedra. Reporta como bloqueados la carpintería, el alambique y el barril: falta material.

## Qué hace con cada recomendación

| Recomendación | Qué hace |
|---|---|
| Separar materiales y obras bloqueadas de las designaciones | No cuenta los materiales que siguen en la carreta. Un taller cuenta como terminado solo en su última etapa. Las obras suspendidas no se vuelven a pedir y salen en `bloqueos`. |
| Tipo de trabajo, suspensión, posición y trabajador | Los pide `LUA_EXTRA`, de solo lectura. Si faltan, lo dice en `avisos`. |
| Estados de cada orden | Diario: `enviada` → `designada` (se ve en el juego) → `iniciada` (la trabaja un enano) → `completada` (apareció el producto). Tras 14 días sin verse pasa a `vencida` y se puede pedir de nuevo. |
| Decir qué falta | `bloqueos` lista la acción y lo que le falta. |

## Qué agrega a las decisiones del agente

- **Primer alambique y primera carpintería desde el día 0.** En el simulador siempre vienen dados, y el genoma no construye alambiques antes del día 84.
- **Madera para un barril** si no hay ninguno vacío.

Donde ya hay talleres decide lo mismo que `AgenteGAMulti`: mismos días en 96 episodios de 2 años. Sin talleres ni granja al empezar, partidas que llegan a 10 años en el simulador (`convenient`, sin agua, 32 semillas):

| Bebidas al inicio | Dificultad | `AgenteGAMulti` | `AgenteGAReal` |
|---|---|---|---|
| 60 | normal y hard | 32/32 | 32/32 |
| 60 | brutal | 0/32 | 32/32 |
| 40 o 20 | normal, hard y brutal | 0/32 | 32/32 |

Con las 60 bebidas de la captura real y dificultad normal, la regla es margen de seguridad. Con menos, es indispensable.

## Conectarlo al runner del PR #14

`runner_pr14.patch` agrega la política `ga_multi` (decide cada 2 días) a `real_game/runner.py`. Se hizo sobre el commit `babf33f`, y las 17 pruebas del runner siguen pasando. La rama necesita además `ga/agente_ga_multi.py` y `ga/real/`, que salen de `main`. Desde la raíz del repositorio:

```bash
git apply estudiantes/dwarf_fortress/ga/real/runner_pr14.patch
```

Vista previa, que no cambia nada en el juego (PowerShell, desde `estudiantes/dwarf_fortress`):

```powershell
py -3.13 -m real_game.runner --policy ga_multi --allow-approximation --out real_game/results/ga_multi_preview.json
```

**La vista previa es el primer paso obligado:** confirma si `LUA_EXTRA` funciona. Hay que comparar lo que reporta (`observation`) con lo que se ve en el juego. Para ejecutar, siempre en una copia desechable y con supervisión, se usan las mismas opciones que con `ga` más `--ga-journal <archivo>.json`, y `--advance-ticks 2400` para avanzar 2 días. El diario guarda el día 0 y las órdenes abiertas, así que hace falta uno nuevo cada vez que se restaure la partida.

Si el envío de una ráfaga falla a la mitad, el diario no registra esa ráfaga. Hay que revisar el juego antes de seguir, como ya pide `HERMY_RUN.md`.

## Supuestos que conviene verificar en el juego

- Que un objeto sin banderas es alcanzable.
- Dificultad `normal` y terreno promedio: no hay equivalente medible.
- Solo los plump helmets cuentan como planta y semilla, igual que en el simulador. Las otras especies se ignoran.
- Las parcelas se suponen vacías, porque no se mide qué está sembrado. Eso hace que amplíe menos la granja.
- Una orden de recolectar o minar no rinde lo mismo que en el simulador. `getplants -n` limita por especie, no por total.
