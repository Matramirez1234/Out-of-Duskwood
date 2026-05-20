COMP9001 Project
Duskwood Engine - A Data-Driven Text Adventure

Duskwood Engine is a lightweight, fully modular, and data-driven terminal adventure game built entirely in Python. The game uses a separated architecture where the core engine mechanics are distinct from the story, environments, and entities, allowing for a completely customizable narrative experience via JSON configuration files.

-------------- Features------------------------------------------------------------------------------------------------------------------------------------------------

* **Data-Driven Architecture: Environments, items, and entities are loaded dynamically from separate JSON databases.
* **Force the pase text Delivery: Features a synchronized, real-time typewriter presentation effect utilizing low-level console stream flushing (`sys.stdout.flush`).
* **Cross-Platform Compatibility: Built using pure Python standard libraries (`os`, `sys`, `time`), ensuring it runs on Windows, macOS, and Linux terminals with no external dependencies.
* **Game States: Safe handling of user inputs, specific narrative event triggers, item inventory requirements, and clear terminal game-over state executions.

----------- Project Structure--------------------------------------------------------------------------------------------------------------------------------------

The project consists of the following 5 core files sitting in the root directory:

* `start.py` - The main executable containing the initialization and core gameplay loop.
* `data_loader.py` - The helper utility responsible for parsing and mapping the JSON databases.
* `environments.json` - The data map defining locations, descriptions, exits, ground items, and entry conditions.
* `items.json` - The data registry for item definitions and parameters.
* `entities.json` - The data registry for enemies and NPCs, including custom narrative story paths.

--------------------- How to Play------------------------------------------------------------------------------------------------------------

Prerequisites
	Python 3.x installed on your machine.

Execution
	Open your terminal or command prompt inside the project folder and run:
	```bash
	python start.py

by: Matias Ramirez Melo

Thanks to Armin, Abby and my father for without them i probably wouldn't have coded anything in my life.