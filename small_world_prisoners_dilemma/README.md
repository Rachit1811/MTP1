# Integrated Small-World Network + Prisoner's Dilemma Simulation

This simulation combines the small-world network model with the Iterated Prisoner's Dilemma to study wealth distribution across different strategy types in a networked environment.

## Overview

Each node in the network represents an agent playing a specific Prisoner's Dilemma strategy. Agents interact with their neighbors over multiple rounds, accumulating wealth (payoffs) through these interactions.

## Network Parameters

- **N = 1942**: Number of nodes (agents)
- **k = 7**: Number of neighbors each node connects to initially
- **p = 0.15**: Rewiring probability

## Strategy Distribution

All 15 strategies are distributed approximately equally across nodes:
- **Green (Nice)**: 7 strategies - Never defect before opponent defects
- **Red (Nasty)**: 5 strategies - Can defect before opponent defects  
- **Blue (Adaptive)**: 3 strategies - Nice but use complex history-based rules

## Simulation Process

1. **Network Creation**: Create Watts-Strogatz small-world network
2. **Strategy Assignment**: Assign strategies to nodes with equal distribution
3. **Interaction Rounds**: Each round, every node interacts with all its neighbors
4. **Prisoner's Dilemma**: Each interaction consists of 200 iterations
5. **Wealth Accumulation**: Nodes accumulate payoffs from all interactions
6. **Analysis**: Analyze wealth distribution by strategy type (color)

## Simulation Parameters

- **NUM_ROUNDS = 10**: Number of interaction rounds
- **NUM_ITERATIONS = 200**: Prisoner's Dilemma iterations per interaction

## Payoff Matrix

| My Action | Opponent | My Payoff | Opponent Payoff |
|-----------|----------|-----------|-----------------|
| C         | C        | 3         | 3               |
| C         | D        | 0         | 5               |
| D         | C        | 5         | 0               |
| D         | D        | 1         | 1               |

## Running the Simulation

```bash
python integrated_simulation.py
```

## Output

The simulation produces:

1. **Console Statistics**:
   - Mean, median, standard deviation of wealth by type
   - Min/max wealth values
   - Comparison across types

2. **Visualizations** (saved as `small_world_pd_wealth_distribution.png`):
   - Box plot of wealth distribution by type
   - Overlaid histograms
   - Mean wealth bar chart with error bars
   - Detailed statistics table

## Expected Insights

1. **Network Effects**: Small-world structure may favor certain strategy types
2. **Wealth Inequality**: Different strategy types may accumulate different wealth levels
3. **Cooperation Patterns**: Nice strategies may perform better in networked environments
4. **Adaptive Strategies**: May exploit network structure for better performance

## Files

- `integrated_simulation.py`: Main simulation script
- `README.md`: This file

## Dependencies

- networkx
- numpy
- matplotlib

Make sure the `prisoners_dilemma` folder with `strategies.py` is in the parent directory.

