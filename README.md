# Leafy Loot V2 🌱

Leafy Loot V2 is a Python incremental gardening game built with Pygame. Collect leaves, buy trees, and grow your garden into a passive leaf-producing operation. Seasons change both plant growth and leaf production.

## Features

- **Collect leaves:** Shake the tree by clicking it or pressing **Space**.
- **Buy plants:** Purchase Maple and Oak trees with leaves earned in-game.
- **Passive production:** Owned trees automatically generate leaves over time.
- **Plant growth:** Trees advance through five growth stages as eligible seasons pass, increasing their production.
- **Four-season cycle:** Spring, Summer, Fall, and Winter each last 30 in-game seconds.
- **Seasonal effects:** Summer boosts leaf production, Winter reduces production, and completed Winters do not contribute to plant growth.
- **Shop sidebar:** View tree prices, the number of trees owned, and production information by species.
- **Live statistics:** Track leaf balance, total trees, production per second, current season, seasonal multiplier, and time remaining.
- **Console interface:** An alternative text-based way to interact with the game's core systems.

## Requirements

- Python 3
- Pygame

Install Pygame with:

```bash
python -m pip install pygame
```

## Running the Game

From the project directory, launch the graphical version:

```bash
python gui.py
```

To run the console version:

```bash
python main.py
```

## Controls

| Action | Control |
| --- | --- |
| Shake the tree | Left-click the tree or press Space |
| Buy Maple | Click the Maple shop button or press B |
| Buy Oak | Click the Oak shop button |
| Exit | Close the game window |

## Seasonal Production

| Season | Production multiplier | Counts toward plant growth? |
| --- | ---: | --- |
| Spring | 1.00× | Yes |
| Summer | 1.25× | Yes |
| Fall | 1.00× | Yes |
| Winter | 0.50× | No |

Each season lasts 30 in-game seconds. Plants progress through five growth stages, with later stages requiring more eligible completed seasons.

## Project Structure

| File | Responsibility |
| --- | --- |
| `gui.py` | Pygame window, interactions, shop sidebar, and on-screen stats |
| `main.py` | Console interface |
| `game.py` | Coordinates gameplay, time, seasons, purchases, and collection |
| `plant.py` | Plant production and growth-stage logic |
| `plant_types.py` | Plant configurations, prices, and production values |
| `garden.py` | Stores plants and calculates their combined output |
| `economy.py` | Tracks and manages the player's leaf balance |
| `shop.py` | Handles plant prices and purchases |
| `test.py` | Automated unit and integration tests |

## Testing

Run the automated test suite from the project directory:

```bash
python -m unittest -v test
```

## Development Status

**Day 6 milestone (December 9, 2026):** The core gameplay loop, Pygame shop, automatic plant growth, seasonal progression, seasonal production multipliers, and season countdown are implemented. The test suite passed 25 tests before the final GUI updates.

### Known Limitations and Future Improvements

- Large time skips do not yet calculate leaf production separately across every season crossed.
- Plant purchases made midway through a season do not yet use a partial-season growth eligibility rule.
- Economy balancing and visual polish are still in progress.

## Project Context

This project is being developed as an object-oriented Python game for the Grow with FAST program. Its core classes separate plant behavior, garden management, currency, shop operations, and game coordination.

**Target MVP:** December 11, 2026  
**Final presentation deadline:** December 13, 2026