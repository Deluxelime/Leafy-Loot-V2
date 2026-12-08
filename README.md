# Leafy Loot V2 🌱

A Python incremental idle game focused on growing and managing plants to generate leaves.

Players can purchase plants, earn leaves through passive production, and manually shake a central tree for additional leaves.

## Current Features

### Plant System
- Maple and Oak saplings with different production rates
- Five growth stages with configurable production multipliers
- Garden management using a collection of Plant objects
- Combined production calculations across all owned plants

### Economy and Shop
- Leaf currency system for earning and spending
- Purchasing Maple and Oak saplings
- Purchase validation and insufficient-funds handling
- Dynamic plant prices retrieved from the Shop

### Gameplay
- Automatic passive leaf production
- Real-time game advancement using Pygame
- Manual harvesting by clicking the central tree or pressing Space
- Clickable Maple and Oak purchase buttons
- Keyboard shortcut for purchasing Maple saplings

### Graphical Interface
- Pygame window with a 60 FPS cap
- Central tree with mouse collision detection
- Garden area and purchase buttons
- Live leaf balance and elapsed-time displays
- Total trees owned counter
- Leaves-per-second (LPS) production counter

### Architecture
- Object-oriented design using Python
- Separate Plant, Garden, Economy, Shop, and Game classes
- Game class coordinating purchasing, harvesting, and production
- Graphical interface separated from core gameplay logic
- Functional console prototype for testing game systems

## Controls

| Control | Action |
|---------|--------|
| Space | Shake tree (+1 leaf) |
| Left-click tree | Shake tree (+1 leaf) |
| Click Buy Maple | Purchase Maple sapling |
| Click Buy Oak | Purchase Oak sapling |
| B | Purchase Maple sapling |
| Close window | Exit game |

## Planned Features

- Visual representation of purchased plants
- Automatic plant growth-stage progression
- Seasonal system affecting plant production
- Improved shop interface
- Save and load system
- Gameplay balancing and scaling plant prices
- Tree-shaking animations and visual feedback
- Golden leaves and harvesting upgrades (optional)

## Running the Game

Install Pygame:

```bash
pip install pygame
```

Launch the graphical game:

```bash
python gui.py
```

Launch the console version:

```bash
python main.py
```

## Project Purpose

Leafy Loot V2 is being developed as an object-oriented programming project for the Grow with FAST Career Readiness Program.

The project demonstrates:
- Object-oriented programming principles
- Separation of responsibilities between classes
- Game state management
- Event-driven programming
- Integration of backend game systems with a graphical interface

## Development Status

**Day 5 Complete — December 8, 2026**

The core incremental gameplay loop is implemented, including passive production, manual harvesting, plant purchasing, and a functional Pygame interface.

Next milestone: Visualizing purchased plants and implementing growth progression.

**Target MVP:** December 11, 2026  
**Final presentation deadline:** December 13, 2026