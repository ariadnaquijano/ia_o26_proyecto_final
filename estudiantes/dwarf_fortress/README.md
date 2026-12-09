
# Dwarf Fortress: gestión inteligente de inventarios e inversión

## Integrantes

- Ariadna Quijano— @ariadnaquijano
- Alondra Valdivia — @alo54
- Ben Zimbrón — @benbenutoravioli

## Descripción del proyecto

El proyecto consiste en desarrollar un agente de inteligencia artificial capaz de administrar los recursos de una fortaleza dentro del videojuego Dwarf Fortress.

El agente deberá tomar decisiones sobre la producción de alimentos y bebidas, la administración de inventarios y la inversión en infraestructura productiva, considerando restricciones de materiales, tiempo, capacidad de almacenamiento y mano de obra.

El objetivo no es desarrollar un agente que controle la totalidad del videojuego, sino estudiar un problema específico de toma de decisiones secuenciales en un entorno dinámico.

## Aplicación de inteligencia artificial

Se busca representar el problema mediante estados, acciones y una función objetivo que permita evaluar las consecuencias de las decisiones del agente.

Se propone comparar tres estrategias:

- Administración de inventarios mediante umbrales.
- Administración de inventarios con inversión fija en infraestructura.
- Administración de inventarios con decisiones adaptativas de inversión.

El método específico de planificación o aprendizaje se determinará a partir de las pruebas de viabilidad del entorno.

## Evaluación

Se comparará el desempeño de las estrategias bajo condiciones iniciales comparables, considerando las siguientes métricas:

- Disponibilidad de alimentos y bebidas.
- Frecuencia y duración de periodos de escasez.
- Costos de producción e inversión.
- Capacidad productiva.
- Aprovechamiento de los recursos disponibles.

## Herramientas

- Dwarf Fortress Classic 53.17.
- DFHack 53.17-r1.
- Python.
- Git y GitHub.

## Cómo correrlo

Con Docker, desde esta carpeta (`estudiantes/dwarf_fortress/`) de un clon del repositorio:

```bash
docker compose up --build
```

Corre los seis agentes finales en el simulador, bajo las condiciones de la evaluación comparativa (dificultad normal, sin enemigos, 168 días, cuatro escenarios), con 2 de sus 20 semillas: 48 episodios. Muestra una tabla de días sobrevividos y guarda cada episodio en `datos/docker/finales.csv`.

| Agente | Qué es |
|---|---|
| `heuristica_v2c` | Heurística V2C definitiva (`strategies/heuristic/final_v2c.py`) |
| `red_neuronal_v3` | Red neuronal v3 con control de órdenes (`strategies/neural_network/`) |
| `rl_agente_c` | Q-learning, agente C (`rl/agente_c.py`) |
| `ga_multi` | Algoritmo genético multiescenario (`ga/agente_ga_multi.py`) |
| `mcts_puro` | MCTS puro, UCT con acceso al simulador (`strategies/mcts/`) |
| `mcts_con_red` | MCTS guiado por la red policy-value, PUCT (`strategies/neural_mcts/`) |

Otros modos:

```bash
# Los agentes finales con las 20 semillas (480 episodios), o solo algunos agentes
docker compose run --rm app python main.py finales --semillas 20
docker compose run --rm app python main.py finales --agentes ga_multi heuristica_v2c

# Reproducir la evaluación comparativa de 720 episodios (9 políticas, en las
# versiones congeladas en evaluacion_comparativa/registry.py) y contrastar cada
# episodio con el reportado en evaluacion_comparativa/evidence/exploratory_168_v2
docker compose run --rm app python main.py comparativa

# Cualquier otro script del proyecto, por ejemplo la evaluación del GA multiescenario
docker compose run --rm app python ga/agente_ga_multi.py
```

Los resultados quedan en `datos/docker/`, que no se sube al repositorio.

**Modelos.** La red de la heurística neuronal no está en el repositorio: el `Dockerfile` la descarga de la [Release `neural-network-v3`](https://github.com/ariadnaquijano/ia_o26_proyecto_final/releases/tag/neural-network-v3) (`mlp_v3_relative.pt` y `normalization_v3_relative.json`) y verifica su SHA-256. La red policy-value viene en `artifacts/policy_value/model.pt`.

**Sin Docker.** Python 3.12 y `pip install -r requirements.txt`; después, desde esta carpeta, `ARTEFACTOS=<carpeta con los modelos> RESULTADOS=<carpeta de salida> python main.py finales`, con los modelos en `<carpeta>/modelos/neural_network/` y `<carpeta>/policy_value/`, fuera del repositorio.

**Juego real.** Lo que corre contra Dwarf Fortress con DFHack (`real_game/`) necesita Windows con el juego instalado y no está en la imagen; ver `real_game/README.md`.
