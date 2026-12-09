# Dwarf Fortress: gestión inteligente de inventarios e inversión

## Integrantes

- Ariadna Quijano — [@ariadnaquijano](https://github.com/ariadnaquijano)
- Alondra Valdivia — [@alo54](https://github.com/alo54)
- Ben Zimbrón — [@benbenutoravioli](https://github.com/benbenutoravioli)

## Descripción del proyecto

Dwarf Fortress es un videojuego de simulación y gestión en el que el jugador debe administrar una fortaleza y garantizar la supervivencia de sus habitantes. Para ello, debe coordinar la producción de alimentos y bebidas, la administración de inventarios, la asignación de recursos y la construcción de infraestructura, considerando las necesidades de la población y las condiciones del entorno.

Nuestro proyecto consiste en desarrollar y comparar estrategias de inteligencia artificial capaces de tomar decisiones sobre la gestión de inventarios, la producción de recursos y la inversión en infraestructura productiva.

El objetivo no es automatizar la totalidad del videojuego, sino resolver un problema específico de toma de decisiones secuenciales en un entorno dinámico, estocástico y sujeto a restricciones.

## Objetivos

- Representar las principales mecánicas de producción, consumo y administración de recursos de Dwarf Fortress mediante un simulador.
- Desarrollar diferentes estrategias de inteligencia artificial para resolver el problema de supervivencia de la fortaleza.
- Evaluar experimentalmente las estrategias bajo diferentes condiciones iniciales y escenarios de escasez.
- Identificar las fortalezas y limitaciones de cada enfoque.
- Adaptar las estrategias seleccionadas a las observaciones y acciones disponibles en Dwarf Fortress mediante DFHack.

## Diseño del simulador

Desarrollamos un simulador en Python que representa las principales mecánicas relacionadas con la supervivencia y la economía de una fortaleza pequeña.

La utilización de un simulador nos permitió realizar experimentos reproducibles, controlar las condiciones iniciales, acelerar las evaluaciones y generar trayectorias de entrenamiento sin depender del tiempo de ejecución del videojuego.

El simulador representa:

- Población y necesidades de alimentación e hidratación.
- Inventarios, materiales y capacidad de almacenamiento.
- Producción de alimentos, bebidas y barriles.
- Agricultura, semillas y ciclos de cultivo.
- Infraestructura productiva.
- Disponibilidad de trabajadores y asignación de trabajos.
- Órdenes de producción y tiempos de ejecución.
- Condiciones ambientales, dificultad y disponibilidad de recursos naturales.

Cada estrategia recibe observaciones del entorno y selecciona acciones que modifican su estado. El objetivo principal es maximizar el tiempo de supervivencia de los habitantes originales de la fortaleza.

El simulador constituye una aproximación a las mecánicas de Dwarf Fortress. No reproduce la totalidad de sus reglas ni garantiza que las transiciones observadas sean equivalentes a las del videojuego.

Documentación:

- [Simulador](simulator/README.md)
- [Contrato de las estrategias](simulator/POLICY_CONTRACT.md)
- [Escenarios](simulator/SCENARIOS.md)
- [Protocolo experimental](simulator/EXPERIMENT_PROTOCOL.md)
- [Mecánicas y limitaciones](simulator/MODEL_CARD.md)

## Estrategias de inteligencia artificial

Exploramos diferentes enfoques de planificación, aprendizaje y optimización para analizar su capacidad de resolver el mismo problema de administración de recursos.

### Heurística adaptativa

Desarrollamos una política que evalúa las acciones factibles mediante una función de puntuación compuesta por cuatro elementos:

- Urgencia de la necesidad.
- Beneficio futuro de la acción.
- Costo de recursos y trabajo.
- Penalización por sobreproducción.

La estrategia selecciona la acción con mayor puntuación, considerando las restricciones del entorno.

A partir de la primera versión, ampliamos progresivamente el espacio de acciones para incorporar la recolección de alimentos, la expansión agrícola, la obtención de madera y la construcción de infraestructura.

Optimizamos sus parámetros mediante búsqueda aleatoria y realizamos experimentos de generalización, sostenibilidad, robustez y ablación.

En una evaluación de 360 episodios, la versión V2C optimizada obtuvo una supervivencia media de 147.73 días, frente a 94.48 días de la primera versión.

Posteriormente, desarrollamos una variante que distingue las capacidades del simulador de aquellas disponibles mediante DFHack.

- [Implementación](strategies/heuristic/)
- [Reporte técnico y resultados](strategies/heuristic/evidence/v2c_publication_c12264b/REPORTE_TECNICO.md)
- [Calibración y transferencia](real_game/v2c_calibration/publication/TECHNICAL_REPORT.md)

### Red neuronal supervisada

Implementamos un perceptrón multicapa con 17 características de entrada, dos capas ocultas de 64 y 32 neuronas y cinco salidas correspondientes a las acciones disponibles.

Exploramos tres metodologías de aprendizaje supervisado:

- Predicción de supervivencia futura a partir de trayectorias simuladas.
- Evaluación contrafactual de las acciones disponibles.
- Aprendizaje de ventajas relativas entre acciones.

La versión seleccionada incorpora un mecanismo de control de órdenes pendientes para evitar solicitudes excesivas de producción.

Aunque identificamos mejoras durante el entrenamiento, la estrategia presentó dificultades para generalizar ante escenarios de escasez de bebidas, por lo que decidimos continuar desarrollando la heurística.

- [Implementación y metodología](strategies/neural_network/README.md)
- [Resultados experimentales](strategies/neural_network/results/)
- [Pesos entrenados](https://github.com/ariadnaquijano/ia_o26_proyecto_final/releases/tag/neural-network-v3)

### Búsqueda en árboles y aprendizaje inspirado en AlphaZero

Exploramos tres variantes de búsqueda y aprendizaje para la toma de decisiones:

- Monte Carlo Tree Search (MCTS), utilizando UCT para seleccionar acciones durante la búsqueda.
- Una red Policy-Value entrenada a partir de demostraciones generadas mediante MCTS.
- Una búsqueda MCTS guiada por la red neuronal mediante PUCT.

Las variantes permitieron analizar las diferencias entre realizar búsquedas durante la toma de decisiones y utilizar una política neuronal entrenada previamente.

Las variantes de búsqueda utilizan información interna del simulador durante sus simulaciones, por lo que se consideran referencias experimentales de tipo oráculo y no agentes directamente transferibles al videojuego.

- [Fundamentos y metodología](strategies/README.md)
- [MCTS](strategies/mcts/)
- [Policy-Value](strategies/policy_value/)
- [MCTS guiado por red neuronal](strategies/neural_mcts/)

### Modelos de lenguaje (LLM)

<!-- PENDIENTE: incorporar la descripción de Alondra sobre el enfoque LLM, su implementación, resultados y motivos para continuar o descartar esta línea. -->

### Aprendizaje por refuerzo

Implementamos estrategias de aprendizaje por refuerzo tabular para aprender decisiones que favorezcan la supervivencia de la fortaleza.

La representación del estado utiliza características discretizadas de las observaciones del simulador. Las acciones se representan mediante un conjunto de macroacciones que permiten reducir el espacio de búsqueda.

Exploramos Q-learning, SARSA y Monte Carlo, considerando la duración de los episodios y la distinción entre la primera muerte de un habitante y la finalización del horizonte experimental.

El agente C, basado en Q-learning, alcanzó el horizonte de diez años simulados en 16 de 32 episodios de prueba bajo el escenario `combined_scarcity` y dificultad `hard`.

- [Implementación, entrenamiento y resultados](rl/README.md)

### Algoritmo genético

Desarrollamos una política de reglas cuyos parámetros se optimizan mediante un algoritmo genético.

Los individuos representan configuraciones de umbrales de producción, reservas objetivo, límites de órdenes, decisiones de inversión y frecuencia de decisión.

El proceso evolutivo utiliza selección por torneo, cruce, mutación y elitismo. La evaluación de los individuos considera el tiempo de supervivencia de la fortaleza.

La primera versión utiliza 19 genes y fue optimizada para el escenario `combined_scarcity` en dificultad `hard`. Alcanzó el horizonte de diez años simulados en 28 de 32 episodios de prueba.

Posteriormente, desarrollamos una segunda versión con 44 genes, optimizada para diferentes escenarios y niveles de dificultad. Esta versión alcanzó el horizonte de diez años en 732 de 768 episodios de prueba, frente a 615 de 768 de la primera versión.

- [Implementación, entrenamiento y resultados](ga/README.md)
- [Adaptación al videojuego](ga/real/README.md)

## Evaluación comparativa

Diseñamos un protocolo experimental común para comparar las estrategias desarrolladas y dos políticas de referencia: una política que únicamente espera y una política basada en umbrales.

La evaluación exploratoria comprende 720 episodios distribuidos en 80 bloques de nueve políticas.

Utilizamos cuatro escenarios:

- `scarce_food`: escasez de alimentos.
- `scarce_drinks`: escasez de bebidas.
- `container_shortage`: escasez de contenedores.
- `combined_scarcity`: escasez simultánea de recursos.

Cada estrategia se evaluó con 20 semillas por escenario, dificultad normal, enemigos desactivados y un horizonte de 168 días.

Las métricas consideradas incluyen:

- Tiempo de supervivencia hasta la primera muerte.
- Proporción de episodios que alcanzan el horizonte.
- Déficit de alimentación e hidratación.
- Producción y utilización de recursos.
- Órdenes pendientes y acciones rechazadas.
- Tiempo de ejecución.

### Resultados

| Política | Supervivencia media (días) | Episodios que alcanzaron el horizonte |
|---|---:|---:|
| WAIT | 36.15 | 0/80 |
| Umbrales | 99.61 | 39/80 |
| Heurística V1 | 98.47 | 40/80 |
| Red neuronal V3 | 60.64 | 20/80 |
| Policy-Value | 100.39 | 40/80 |
| MCTS | 102.14 | 40/80 |
| MCTS guiado por red neuronal | 101.79 | 40/80 |
| Q-learning (Agente C) | 83.25 | 19/80 |
| Algoritmo genético | 162.56 | 75/80 |

El algoritmo genético obtuvo la mayor supervivencia media bajo las condiciones de esta evaluación.

La evaluación tiene carácter exploratorio. Las estrategias conservan sus espacios de observación, acciones y frecuencias de decisión originales. Además, algunas semillas coinciden con semillas utilizadas previamente durante el entrenamiento de determinadas políticas.

Por estas razones, los resultados permiten comparar los sistemas implementados, pero no establecer una superioridad general de un algoritmo sobre los demás.

Los resultados corresponden a las versiones evaluadas en ese momento, anteriores a algunas de las mejoras posteriores de las estrategias.

Documentación:

- [Evaluador experimental](evaluacion_comparativa/README.md)
- [Protocolo experimental](evaluacion_comparativa/PROTOCOL.md)
- [Reporte comparativo, tablas y resultados](evaluacion_comparativa/evidence/exploratory_168_v2/REPORT.md)
- [Evidencia experimental](evaluacion_comparativa/evidence/exploratory_168_v2/)

## Selección y mejora de estrategias

A partir de la evaluación comparativa, decidimos continuar trabajando principalmente con tres estrategias:

- Heurística adaptativa.
- Policy-Value.
- Algoritmo genético.

La selección consideró los resultados experimentales, las posibilidades de mejorar cada política y su compatibilidad con la información y las acciones disponibles en el videojuego.

Las evaluaciones posteriores de cada estrategia se documentan por separado, ya que emplean distintos protocolos y condiciones experimentales.

## Integración con Dwarf Fortress

Utilizamos DFHack como interfaz entre las estrategias implementadas en Python y Dwarf Fortress.

La integración requiere obtener información sobre el estado de la fortaleza, identificar las acciones disponibles, verificar sus condiciones de ejecución y comunicar las decisiones de las estrategias al videojuego.

Durante el desarrollo identificamos diferencias importantes entre las observaciones y acciones del simulador y las disponibles en DFHack. Entre ellas se encuentran la accesibilidad de los recursos, la disponibilidad de talleres, el seguimiento de las órdenes de producción y las acciones de construcción y recolección.

Estas diferencias motivaron el desarrollo de adaptadores y mecanismos de validación específicos para la integración con el videojuego.

<!-- PENDIENTE: incorporar la arquitectura definitiva de integración, las estrategias ejecutadas en Dwarf Fortress, los resultados de las pruebas reales y el alcance de las acciones verificadas. -->

Los resultados de supervivencia obtenidos en simulación no constituyen evidencia de supervivencia en Dwarf Fortress.

## Cómo correrlo

### Requisitos

- Git.
- Docker y Docker Compose.
- Conexión a internet para descargar los modelos entrenados.
- Para la ejecución en el videojuego: Dwarf Fortress Classic y una instalación compatible de DFHack.

### Obtener el proyecto

```bash
git clone https://github.com/ariadnaquijano/ia_o26_proyecto_final.git
cd ia_o26_proyecto_final/estudiantes/dwarf_fortress
```

### Ejecución mediante Docker

```bash
docker compose up --build
```

Corre los siete agentes finales en el simulador, bajo las condiciones de la evaluación comparativa (dificultad normal, sin enemigos, 168 días, cuatro escenarios), con 2 de sus 20 semillas: 56 episodios, en menos de un minuto. Cada agente usa la observación y el ritmo de decisión con que se evaluó. Muestra una tabla de días sobrevividos y guarda cada episodio en `datos/docker/finales.csv`.

| Agente | Qué es |
|---|---|
| `heuristica_v2c` | Heurística V2C con construcción de talleres, `v2c_capability_aware` (`real_game/v2c_calibration/capability_variant.py`) |
| `policy_value` | Red Policy-Value (`strategies/policy_value/`) |
| `red_neuronal_v3` | Red neuronal v3 con control de órdenes (`strategies/neural_network/`) |
| `rl_agente_c` | Q-learning, agente C (`rl/agente_c.py`) |
| `ga_multi` | Algoritmo genético multiescenario (`ga/agente_ga_multi.py`) |
| `mcts_puro` | MCTS puro, UCT con acceso al simulador (`strategies/mcts/`) |
| `mcts_con_red` | MCTS guiado por la red policy-value, PUCT (`strategies/neural_mcts/`) |

Otros modos:

```bash
# Los agentes finales con las 20 semillas (560 episodios), o solo algunos agentes
docker compose run --rm app python main.py finales --semillas 20
docker compose run --rm app python main.py finales --agentes ga_multi heuristica_v2c

# Reproducir la evaluación comparativa de 720 episodios (9 políticas, en las
# versiones congeladas en evaluacion_comparativa/registry.py), contrastar cada
# episodio con el reportado y regenerar sus tablas y gráficas (unos 15 minutos)
docker compose run --rm app python main.py comparativa

# Cualquier otro script del proyecto, por ejemplo la evaluación del GA multiescenario
docker compose run --rm app python ga/agente_ga_multi.py
```

Los resultados quedan en `datos/docker/`, que no se sube al repositorio. `compose.yaml` monta el repositorio completo en modo de solo lectura, porque el evaluador comparativo verifica con git que cada agente sea el mismo que se comparó; por eso hay que correrlo desde un clon.

La imagen usa Python 3.12.4 y las versiones de PyTorch y NumPy registradas en la evaluación comparativa. El `Dockerfile` descarga los pesos de la red neuronal de la Release y verifica su SHA-256, y toma la red Policy-Value de `artifacts/policy_value/model.pt`: con Docker no hace falta el paso siguiente.

### Obtener los modelos entrenados

Los pesos entrenados de la red neuronal supervisada y sus parámetros de normalización se distribuyen por separado del código fuente mediante GitHub Releases.

Desde la carpeta del proyecto, ejecutar:

```bash
mkdir -p modelos/neural_network

curl -fL https://github.com/ariadnaquijano/ia_o26_proyecto_final/releases/download/neural-network-v3/mlp_v3_relative.pt -o modelos/neural_network/mlp_v3_relative.pt

curl -fL https://github.com/ariadnaquijano/ia_o26_proyecto_final/releases/download/neural-network-v3/normalization_v3_relative.json -o modelos/neural_network/normalization_v3_relative.json
```

Los archivos también pueden descargarse directamente desde la [Release de la red neuronal V3](https://github.com/ariadnaquijano/ia_o26_proyecto_final/releases/tag/neural-network-v3).

<!-- PENDIENTE: incorporar la descarga de los modelos Policy-Value y Neural MCTS. -->

### Ejecución del simulador

El simulador utiliza Python 3.10 o superior. Su implementación base no requiere dependencias externas.

Desde la carpeta `simulator/`:

```bash
python3 -m dwarf_sim run --policy threshold --scenario convenient --duration-years 1 --seed 42 --out results/first_run
```

Para ejecutar una comparación de políticas de referencia:

```bash
python3 -m dwarf_sim benchmark --policies wait threshold investor --scenario combined_scarcity --seeds 11 22 33 --duration-years 2 --out results/comparison
```

Los comandos adicionales, escenarios y parámetros se encuentran en la [documentación del simulador](simulator/README.md).

### Reproducción de los experimentos

Cada estrategia incluye documentación sobre su implementación, entrenamiento, dependencias, evaluación y resultados.

Los datos utilizados durante el entrenamiento de las estrategias neuronales se generan mediante trayectorias del simulador. Los procedimientos para reproducir estos datos se encuentran en la documentación de las estrategias correspondientes.

Para reproducir la evaluación comparativa, consultar las [instrucciones del evaluador experimental](evaluacion_comparativa/README.md).

### Ejecución en Dwarf Fortress

<!-- PENDIENTE: incorporar los requisitos de instalación, configuración de DFHack y comandos definitivos de ejecución proporcionados por Alondra. -->

## Estructura del repositorio

```text
dwarf_fortress/
├── simulator/                # Simulador y documentación
├── strategies/               # Heurística, redes neuronales y búsqueda
├── rl/                       # Aprendizaje por refuerzo
├── ga/                       # Algoritmos genéticos
├── evaluacion_comparativa/   # Evaluador y resultados comparativos
├── real_game/                # Adaptación al videojuego
├── diagnostics/              # Herramientas de diagnóstico
├── research/                 # Investigación inicial
├── evidencia/                # Evidencia del trabajo
├── results/                  # Resultados de pruebas
├── BITACORA.md
├── README.md
├── proyecto.toml
├── Dockerfile
├── compose.yaml
└── LICENSE
```

## Limitaciones

- El simulador representa un subconjunto de las mecánicas de Dwarf Fortress y utiliza aproximaciones para determinados procesos.
- Las estrategias no comparten exactamente las mismas observaciones, acciones ni frecuencias de decisión.
- Los resultados de la evaluación comparativa inicial tienen carácter exploratorio.
- Las estrategias de búsqueda que utilizan el estado interno del simulador no son directamente transferibles al videojuego.
- Alcanzar el horizonte de un episodio no garantiza la supervivencia indefinida de la fortaleza.
- La transferencia al videojuego depende de la información y las acciones que pueden obtenerse y ejecutarse mediante DFHack.

## Evidencia del trabajo

El desarrollo, los experimentos, los entrenamientos y las pruebas realizados por los integrantes del equipo se encuentran documentados en la [bitácora](BITACORA.md), los reportes técnicos de cada estrategia y el historial de commits del repositorio.

## Licencia

El proyecto se distribuye bajo la licencia [MIT](LICENSE).
