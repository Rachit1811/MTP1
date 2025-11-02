"""
Iterated Prisoner's Dilemma Simulation

This script runs the Iterated Prisoner's Dilemma tournament
with multiple strategies over 200 iterations and tracks returns.
"""

import random
import numpy as np
import matplotlib.pyplot as plt
from strategies import (
    # Always strategies
    AlwaysCooperate, AlwaysDefect,
    # Tit-for-Tat variants
    TitForTat, SuspiciousTitForTat, TitForTwoTats, GenerousTitForTat,
    # Forgiveness/Grudge
    Grudger,
    # Testing/Probing
    NaiveProber, RemorsefulProber,
    # Adaptive
    Pavlov, Gradual, Adaptive,
    # Majority
    HardMajority, SoftMajority,
    # Random
    Random
)


# Payoff matrix for Prisoner's Dilemma
# (player_action, opponent_action) -> (player_payoff, opponent_payoff)
PAYOFF_MATRIX = {
    ('C', 'C'): (3, 3),  # Mutual cooperation (Reward)
    ('C', 'D'): (0, 5),  # Sucker's payoff vs Temptation
    ('D', 'C'): (5, 0),  # Temptation vs Sucker's payoff
    ('D', 'D'): (1, 1),  # Mutual defection (Punishment)
}


def calculate_payoff(my_action, opponent_action):
    """
    Calculate payoffs for both players.
    
    Parameters:
    -----------
    my_action : str
        'C' for Cooperate, 'D' for Defect
    opponent_action : str
        'C' for Cooperate, 'D' for Defect
    
    Returns:
    --------
    tuple
        (my_payoff, opponent_payoff)
    """
    return PAYOFF_MATRIX[(my_action, opponent_action)]


def play_round(strategy1, strategy2, iteration):
    """
    Play one round of the prisoner's dilemma.
    
    Parameters:
    -----------
    strategy1 : Strategy
        First player's strategy
    strategy2 : Strategy
        Second player's strategy
    iteration : int
        Current iteration number
    
    Returns:
    --------
    tuple
        ((action1, action2), (payoff1, payoff2))
    """
    action1 = strategy1.choose_action(iteration)
    action2 = strategy2.choose_action(iteration)
    
    payoff1, payoff2 = calculate_payoff(action1, action2)
    
    # Update histories
    strategy1.update_history(action1, action2)
    strategy2.update_history(action2, action1)
    
    # Update total payoffs
    strategy1.total_payoff += payoff1
    strategy2.total_payoff += payoff2
    
    return (action1, action2), (payoff1, payoff2)


def run_tournament(strategies, num_iterations=200):
    """
    Run a round-robin tournament between all strategies.
    
    Parameters:
    -----------
    strategies : list
        List of Strategy instances
    num_iterations : int
        Number of iterations per matchup
    
    Returns:
    --------
    dict
        Dictionary mapping strategy names to total payoffs
    """
    num_strategies = len(strategies)
    results = {strategy.name: 0 for strategy in strategies}
    
    print(f"\nRunning tournament with {num_strategies} strategies...")
    print(f"Each matchup: {num_iterations} iterations\n")
    
    # Round-robin tournament
    match_count = 0
    total_matches = num_strategies * (num_strategies - 1) // 2
    
    for i in range(num_strategies):
        for j in range(i + 1, num_strategies):
            match_count += 1
            strategy1 = strategies[i]
            strategy2 = strategies[j]
            
            # Reset strategies for new matchup
            strategy1.reset()
            strategy2.reset()
            
            print(f"Match {match_count}/{total_matches}: {strategy1.name} vs {strategy2.name}...", end=" ")
            
            # Play all iterations
            for iteration in range(num_iterations):
                (action1, action2), (payoff1, payoff2) = play_round(strategy1, strategy2, iteration)
            
            # Add payoffs to results
            results[strategy1.name] += strategy1.total_payoff
            results[strategy2.name] += strategy2.total_payoff
            
            print(f"Done (Scores: {strategy1.name}={strategy1.total_payoff:.0f}, "
                  f"{strategy2.name}={strategy2.total_payoff:.0f})")
    
    return results


def visualize_results(results, num_iterations):
    """
    Visualize tournament results.
    
    Parameters:
    -----------
    results : dict
        Dictionary mapping strategy names to total payoffs
    num_iterations : int
        Number of iterations per matchup
    """
    # Sort by payoff
    sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
    names = [item[0] for item in sorted_results]
    payoffs = [item[1] for item in sorted_results]
    
    # Create figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Color coding based on strategy type (broader definition):
    # Green = Nice (never defects before opponent has defected): Tit-for-Tat variants, Majority, etc.
    # Red = Nasty (can defect before opponent defects): Always Defect, Suspicious Tit-for-Tat, Random, Probers
    # Blue = Adaptive/Complex (nice but adapt based on complex history-based rules): Pavlov, Gradual, Adaptive
    # Orange = (Not used - all testing strategies are red now)
    def get_color(name):
        # Check red FIRST (before green) because "Suspicious Tit-for-Tat" contains "Tit-for-Tat"
        if any(x in name for x in ['Always Defect', 'Suspicious Tit-for-Tat', 'Random', 'Prober']):
            return 'red'  # Nasty strategies (can defect before opponent defects)
        elif any(x in name for x in ['Always Cooperate', 'Tit-for-Tat', 'Tit-for-Two-Tats', 
                                    'Generous Tit-for-Tat', 'Hard Majority', 'Soft Majority', 'Grudger']):
            return 'green'  # Nice strategies (never defect before opponent defects)
        elif any(x in name for x in ['Pavlov', 'Gradual', 'Adaptive']):
            return 'blue'  # Adaptive/Complex strategies (nice but adapt based on complex rules)
        else:
            return 'gray'
    
    colors = [get_color(name) for name in names]
    
    ax1.barh(range(len(names)), payoffs, color=colors)
    ax1.set_yticks(range(len(names)))
    ax1.set_yticklabels(names)
    ax1.set_xlabel('Total Payoff')
    ax1.set_title(f'Total Payoffs After {num_iterations} Iterations Each Matchup')
    ax1.grid(axis='x', alpha=0.3)
    ax1.invert_yaxis()
    
    # Add value labels on bars
    for i, payoff in enumerate(payoffs):
        ax1.text(payoff + max(payoffs) * 0.01, i, f'{payoff:.0f}', 
                va='center', fontsize=9)
    
    # Average payoff per round
    num_strategies = len(names)
    matches_per_strategy = num_strategies - 1
    avg_payoffs = [p / (matches_per_strategy * num_iterations) for p in payoffs]
    
    ax2.barh(range(len(names)), avg_payoffs, color=colors)
    ax2.set_yticks(range(len(names)))
    ax2.set_yticklabels(names)
    ax2.set_xlabel('Average Payoff per Round')
    ax2.set_title('Average Payoff per Round')
    ax2.grid(axis='x', alpha=0.3)
    ax2.invert_yaxis()
    
    # Add value labels
    for i, avg_payoff in enumerate(avg_payoffs):
        ax2.text(avg_payoff + max(avg_payoffs) * 0.01, i, f'{avg_payoff:.2f}', 
                va='center', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('prisoners_dilemma_results.png', dpi=300, bbox_inches='tight')
    print("\nResults saved to 'prisoners_dilemma_results.png'")
    plt.show()


def print_results(results, num_iterations):
    """Print detailed results."""
    sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
    
    print("\n" + "="*70)
    print("TOURNAMENT RESULTS")
    print("="*70)
    print(f"Total iterations per matchup: {num_iterations}")
    print(f"Number of strategies: {len(results)}\n")
    
    print(f"{'Rank':<6} {'Strategy':<30} {'Total Payoff':<15} {'Avg/Round':<12}")
    print("-"*70)
    
    num_strategies = len(sorted_results)
    matches_per_strategy = num_strategies - 1
    
    for rank, (name, payoff) in enumerate(sorted_results, 1):
        avg_per_round = payoff / (matches_per_strategy * num_iterations)
        print(f"{rank:<6} {name:<30} {payoff:<15.0f} {avg_per_round:<12.3f}")
    
    print("="*70 + "\n")


def main():
    """Main simulation function."""
    # Create all 15 classic strategies
    strategies = [
        # Always strategies (2)
        AlwaysCooperate(),
        AlwaysDefect(),
        # Tit-for-Tat variants (4)
        TitForTat(),
        SuspiciousTitForTat(),
        TitForTwoTats(),
        GenerousTitForTat(forgiveness_prob=0.1),
        # Forgiveness/Grudge (1)
        Grudger(),
        # Testing/Probing (2)
        NaiveProber(probe_prob=0.1),
        RemorsefulProber(probe_prob=0.1),
        # Adaptive (3)
        Pavlov(),
        Gradual(),
        Adaptive(memory=5),
        # Majority (2)
        HardMajority(),
        SoftMajority(),
        # Random (1)
        Random(),
    ]
    
    # Run tournament
    num_iterations = 200
    results = run_tournament(strategies, num_iterations=num_iterations)
    
    # Print results
    print_results(results, num_iterations)
    
    # Visualize results
    visualize_results(results, num_iterations)


if __name__ == "__main__":
    main()

