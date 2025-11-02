# Iterated Prisoner's Dilemma Simulation

This simulation implements the Iterated Prisoner's Dilemma with multiple strategies, running 200 iterations per matchup in a round-robin tournament.

## Prisoner's Dilemma Payoff Matrix

| Player \ Opponent | Cooperate (C) | Defect (D) |
|-------------------|---------------|------------|
| **Cooperate (C)** | 3, 3 (Reward) | 0, 5 (Sucker) |
| **Defect (D)**    | 5, 0 (Temptation) | 1, 1 (Punishment) |

- **Mutual Cooperation (C,C)**: Both get 3 points (Reward)
- **Temptation (D,C)**: Defector gets 5, Cooperator gets 0
- **Sucker's Payoff (C,D)**: Cooperator gets 0, Defector gets 5
- **Mutual Defection (D,D)**: Both get 1 point (Punishment)

## Strategies (15 Classic Strategies)

**📖 For detailed explanations with examples, see [STRATEGIES_GUIDE.md](STRATEGIES_GUIDE.md)**

### Always Strategies (2)
- **Always Cooperate**: Always cooperates (naive but nice) - Green
- **Always Defect**: Always defects (exploitative) - Red

### Tit-for-Tat Variants (4) - Green
- **Tit-for-Tat**: Starts with cooperation, then copies opponent's last move (forgiving)
- **Suspicious Tit-for-Tat**: Starts by defecting, then copies opponent - Red
- **Tit-for-Two-Tats**: Cooperates unless opponent defects twice in a row (more forgiving)
- **Generous Tit-for-Tat**: Like Tit-for-Tat but sometimes forgives defections

### Forgiveness/Grudge (1)
- **Grudger (Never Forgive)**: Cooperates until opponent defects, then always defects - Green

### Testing/Probing (2) - Red
- **Naive Prober**: Like Tit-for-Tat but occasionally defects to test opponent (can defect before opponent defects)
- **Remorseful Prober**: Like Naive Prober but shows remorse if opponent retaliates (can defect before opponent defects)

### Adaptive (3) - Blue
- **Pavlov (Win-Stay-Lose-Shift)**: Repeats last action if it was successful, switches otherwise
- **Gradual**: Defects a number of times equal to opponent's total defections, then cooperates twice
- **Adaptive**: Adapts based on opponent's recent behavior (last 5 rounds)

### Majority (2)
- **Hard Majority**: Defects if opponent has defected more than cooperated - Green
- **Soft Majority**: Similar to Hard Majority but more forgiving (20% threshold) - Green

### Random (1) - Red
- **Random**: Randomly chooses cooperate or defect with 50/50 probability (can defect before opponent defects)

## Running the Simulation

```bash
python prisoners_dilemma_sim.py
```

The simulation will:
1. Run a round-robin tournament (each strategy plays every other strategy)
2. Each matchup consists of 200 iterations
3. Track total payoffs for each strategy
4. Display results as a table and visualizations

## Output

- **Console output**: Detailed results table showing rankings and payoffs
- **Visualization**: Two plots:
  - Total payoffs across all matchups
  - Average payoff per round
- **Saved figure**: `prisoners_dilemma_results.png`

## Results Interpretation

- **Higher total payoff**: Better performance across all matchups
- **Higher average per round**: More efficient strategy
- Strategies are color-coded (using broader definition: "nice" = never defects before opponent has defected):
  - **Green**: Nice strategies (never defect before opponent defects)
  - **Red**: Nasty strategies (can defect before opponent defects)
  - **Blue**: Adaptive/Complex strategies (nice but use complex history-based rules)

## Expected Insights

1. **Tit-for-Tat** typically performs well - it's forgiving but not exploitable
2. **Always Defect** does poorly against other defectors but exploits cooperators
3. **Always Cooperate** gets exploited by defectors
4. **Nasty strategies** often perform poorly in long-term tournaments
5. **Nice strategies** tend to perform better overall
6. **Adaptive strategies** can outperform simple strategies in diverse tournaments
7. **Random** typically performs poorly due to lack of cooperation
8. **Testing strategies** (Probers) can defect before opponent defects, so they're classified as nasty (red)

## Customization

You can modify:
- Number of iterations (`num_iterations` in `main()`)
- Add new strategies by extending the `Strategy` base class
- Adjust payoff matrix values in `PAYOFF_MATRIX`
- Change strategy parameters (e.g., forgiveness probability)

