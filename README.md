# Delhi Metro Journey Planner

A command-line Python simulator developed as an introductory programming coursework project at IIIT Delhi.

## Features
- Graph representation of the Blue, Magenta, Red and Violet lines, including Blue Line branches.
- Breadth-first route search, estimated travel times and interchange handling.
- Approximate train arrivals and fare estimates.

## Run
Requires Python 3; no third-party packages. Open a terminal in this directory:

```sh
python metro_simulator.py
```
Choose mode 1 for train timings or mode 2 for journey planning. Enter exact station names and times in HH:MM format.

Example: mode 2, Dwarka Sector 21 to Dwarka Sector 9, 09:00. The simulator reports 6 minutes of travel and an estimated INR 30 fare.

## Limitations
This is an academic simulation, not an official or live journey planner. Route data and fare assumptions are approximate, based on 2024–2025 information. BFS minimises edges, not necessarily travel time. Station names and times require valid input; interchange modelling is simplified.

## Data and attribution
Original coursework documentation cites [DMRC](https://delhimetrorail.com), YoMetro, Maps of India and transit apps, and acknowledges GitHub Copilot assistance. The underlying dataset is retained as submitted; verify redistribution permissions before publishing.

## Future work
Weighted shortest paths, validated data, robust input handling and an interactive interface.
