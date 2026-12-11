# Leafy Loot V2 🌱

Leafy Loot V2 is a Python incremental gardening game built with **Pygame**. Collect leaves, purchase trees, grow your garden, and invest in upgrades to increase your passive leaf production.

The game features a four-season cycle that affects plant growth, leaf production, background colors, and music.

This project was developed as part of the **Grow with FAST** program to practice object-oriented programming, software design, and game development.

## Features

### Core Gameplay
- **Manual Harvesting:** Click the tree or press Space to collect leaves.
- **Seven Tree Species:** Maple, Oak, Willow, Ginkgo, Ancient Banyan, Crystal Tree, and Spirit Blossom.
- **Passive Production:** Purchased trees automatically generate leaves over time.
- **Dynamic Pricing:** Each purchase increases that species' next price by 25%.
- **Plant Growth:** Trees progress through five growth stages, gradually increasing production.

### Seasonal System
- Four seasons: Spring, Summer, Fall, and Winter.
- Each season lasts 30 seconds.
- Summer increases leaf production by 25%.
- Winter reduces leaf production by 50%.
- Plants grow after eligible seasons are completed.
- The Greenhouse upgrade allows plants to grow during Winter.
- Seasonal colors change the garden, tree, and interface.
- Background music changes with the seasons.

### Upgrade System
Nine purchasable upgrades are available:

**Fertilizer Upgrades**
- Basic Fertilizer
- Rich Compost
- Growth Formula
- Enriched Soil
- Miracle Fertilizer

Each fertilizer provides an additional 25% leaf production.

**Irrigation Upgrades**
- Basic Irrigation
- Sprinkler System
- Automated Irrigation

Each irrigation upgrade provides an additional 10% leaf production.

**Special Upgrade**
- Greenhouse: Allows trees to grow during Winter.

All upgrades are independent, can be purchased once, and have additive production bonuses.

### Graphical Interface
- Interactive garden with a clickable tree.
- Scrollable shop with separate Trees and Upgrades tabs.
- Dynamic plant prices and production statistics.
- Upgrade descriptions and ownership indicators.
- Live leaf balance, tree count, and leaves per second.
- Current season and countdown timer.
- Seasonal interface palettes and background music.

## Requirements

- Python 3.10 or newer
- pygame-ce

Install pygame-ce using:

```bash
python -m pip install pygame-ce
```

## Running the Game

Launch the graphical version from the project directory:

```bash
python gui.py
```

The original console prototype is also available:

```bash
python main.py
```

The graphical version is the primary game. The console version demonstrates the earlier gameplay systems.

## Controls

| Action | Control |
| --- | --- |
| Shake Tree | Left-click tree or Space |
| Purchase Tree | Click a button in Trees tab |
| Purchase Upgrade | Click a button in Upgrades tab |
| Switch Shop Tabs | Click Trees or Upgrades |
| Scroll Shop | Mouse wheel |
| Quick-Buy Maple | B |
| Exit Game | Close window |

## Plant Growth

Plants progress through five growth stages.

| Stage | Production Multiplier |
| --- | --- |
| 1 | 1.00x |
| 2 | 1.05x |
| 3 | 1.10x |
| 4 | 1.15x |
| 5 | 1.20x |

Growth requires completing eligible seasons.

| Current Stage | Seasons Required to Advance |
| --- | --- |
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 4 |

Unused growth progress carries forward toward the next stage.

## Seasonal Production

| Season | Production Multiplier | Growth Eligible |
| --- | --- | --- |
| Spring | 1.00x | Yes |
| Summer | 1.25x | Yes |
| Fall | 1.00x | Yes |
| Winter | 0.50x | With Greenhouse |

Total leaf production depends on:

1. Combined production of owned plants.
2. Each plant's growth stage.
3. The current seasonal multiplier.
4. Purchased production upgrades.

## Seasonal Music

The game supports separate background music for each season.

Audio files are loaded from:

```text
assets/
└── music/
    ├── spring.opus
    ├── summer.opus
    ├── fall.opus
    └── winter.opus
```

The music system automatically changes tracks when the season changes.

**Note:** Copyrighted commercial game soundtracks are not included in this repository. Redistributed versions should use music with appropriate permissions.

## Project Structure

| File | Responsibility |
| --- | --- |
| gui.py | Pygame interface, input handling, rendering, seasonal colors, and music |
| main.py | Original console interface |
| game.py | Coordinates gameplay, seasons, time, growth, and leaf collection |
| plant.py | Individual plant production and growth |
| plant_types.py | Plant species configurations |
| garden.py | Stores plants and calculates total production |
| economy.py | Manages the player's leaf balance |
| shop.py | Handles plant purchases and dynamic prices |
| upgrades.py | Handles upgrade purchases, ownership, and bonuses |
| test.py | Automated regression tests |

The project uses object-oriented design to separate game logic from the graphical interface.

This allows the core gameplay systems to be tested independently of Pygame.

## Testing

The project includes automated tests covering plant production, growth stages, garden management, economy transactions, shop purchases, and seasonal gameplay.

Run the tests using:

```bash
python -m unittest -v test
```

Tests should be updated and rerun after changing production values, prices, or class constructors.

## Development Status

**December 11, 2026**

The current local development version includes:

- Core incremental gameplay
- Seven purchasable tree species
- Five plant growth stages
- Seasonal production and growth
- Nine purchasable upgrades
- Scrollable Trees and Upgrades shop
- Seasonal color palettes
- Seasonal background music implementation
- Live production statistics
- Console prototype
- Automated testing framework

### Remaining Work

- Final economy balancing
- Final regression testing
- Verify all seasonal music transitions
- Verify Greenhouse growth during Winter
- Record the gameplay demonstration

### Known Limitations

- Large time skips do not calculate production separately for every season crossed.
- Partial-season growth eligibility is not implemented.
- Growth stages do not yet have unique visual sprites.
- Save/load persistence between sessions is not implemented.

## Project Context

Leafy Loot V2 was developed for the **Grow with FAST** program.

The project focuses on applying object-oriented programming principles, separating responsibilities between classes, managing game state, implementing incremental systems, and testing functionality.

The game began as a console prototype before being expanded into a graphical application using Pygame.

**MVP Target:** December 11, 2026

**Final Presentation Deadline:** December 13, 2026