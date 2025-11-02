"""
Integrated Small-World Network + Prisoner's Dilemma Simulation

This simulation combines:
- Small-world network (Watts-Strogatz) with specified parameters
- Prisoner's Dilemma strategies assigned to nodes
- Wealth accumulation through repeated interactions
- Analysis of wealth distribution by strategy type
"""

import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import random
from collections import defaultdict
import sys
import os

# Add prisoners_dilemma directory to path to import strategies
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
prisoners_dilemma_dir = os.path.join(parent_dir, 'prisoners_dilemma')
sys.path.insert(0, prisoners_dilemma_dir)

from strategies import (
    AlwaysCooperate, AlwaysDefect, TitForTat, SuspiciousTitForTat,
    TitForTwoTats, GenerousTitForTat, Grudger, NaiveProber, RemorsefulProber,
    Pavlov, Gradual, Adaptive, HardMajority, SoftMajority, Random
)


# Network parameters
N = 1942
K = 7
P = 0.15

# Simulation parameters
NUM_ITERATIONS = 200  # Number of prisoner's dilemma rounds per interaction
NUM_ROUNDS = 10  # Number of rounds where nodes interact with neighbors


# Payoff matrix for Prisoner's Dilemma
PAYOFF_MATRIX = {
    ('C', 'C'): (3, 3),
    ('C', 'D'): (0, 5),
    ('D', 'C'): (5, 0),
    ('D', 'D'): (1, 1),
}


def calculate_payoff(my_action, opponent_action):
    """Calculate payoffs for both players."""
    return PAYOFF_MATRIX[(my_action, opponent_action)]


def get_strategy_type_color(strategy_name):
    """
    Classify strategy by type (color).
    Uses broader definition: Nice = never defects before opponent defects.
    """
    if any(x in strategy_name for x in ['Always Defect', 'Suspicious Tit-for-Tat', 'Random', 'Prober']):
        return 'red'  # Nasty
    elif any(x in strategy_name for x in ['Always Cooperate', 'Tit-for-Tat', 'Tit-for-Two-Tats',
                                          'Generous Tit-for-Tat', 'Hard Majority', 'Soft Majority', 'Grudger']):
        return 'green'  # Nice
    elif any(x in strategy_name for x in ['Pavlov', 'Gradual', 'Adaptive']):
        return 'blue'  # Adaptive
    else:
        return 'gray'


def create_all_strategies():
    """Create instances of all 15 strategies."""
    return [
        AlwaysCooperate(),
        AlwaysDefect(),
        TitForTat(),
        SuspiciousTitForTat(),
        TitForTwoTats(),
        GenerousTitForTat(forgiveness_prob=0.1),
        Grudger(),
        NaiveProber(probe_prob=0.1),
        RemorsefulProber(probe_prob=0.1),
        Pavlov(),
        Gradual(),
        Adaptive(memory=5),
        HardMajority(),
        SoftMajority(),
        Random(),
    ]


def assign_strategies_to_nodes(G, strategies):
    """
    Assign strategies to nodes with approximately equal distribution.
    
    Returns:
    --------
    dict: node_id -> strategy_instance
    dict: node_id -> strategy_type_color
    """
    node_strategies = {}
    node_colors = {}
    
    num_strategies = len(strategies)
    nodes = list(G.nodes())
    random.shuffle(nodes)  # Randomize node order
    
    # Distribute strategies as evenly as possible
    for i, node in enumerate(nodes):
        strategy_idx = i % num_strategies
        strategy = strategies[strategy_idx]
        
        # Create a fresh instance for each node (important!)
        strategy_class = type(strategy)
        
        # Handle strategies that need parameters
        if isinstance(strategy, GenerousTitForTat):
            new_strategy = GenerousTitForTat(forgiveness_prob=0.1)
        elif isinstance(strategy, NaiveProber):
            new_strategy = NaiveProber(probe_prob=0.1)
        elif isinstance(strategy, RemorsefulProber):
            new_strategy = RemorsefulProber(probe_prob=0.1)
        elif isinstance(strategy, Adaptive):
            new_strategy = Adaptive(memory=5)
        else:
            new_strategy = strategy_class()
        
        node_strategies[node] = new_strategy
        node_colors[node] = get_strategy_type_color(new_strategy.name)
    
    return node_strategies, node_colors


def play_prisoners_dilemma(strategy1, strategy2, num_iterations):
    """
    Play iterated prisoner's dilemma between two strategies.
    
    Returns:
    --------
    tuple: (payoff1, payoff2)
    """
    strategy1.reset()
    strategy2.reset()
    
    payoff1_total = 0
    payoff2_total = 0
    
    for iteration in range(num_iterations):
        action1 = strategy1.choose_action(iteration)
        action2 = strategy2.choose_action(iteration)
        
        payoff1, payoff2 = calculate_payoff(action1, action2)
        payoff1_total += payoff1
        payoff2_total += payoff2
        
        strategy1.update_history(action1, action2)
        strategy2.update_history(action2, action1)
    
    return payoff1_total, payoff2_total


def run_network_simulation(G, node_strategies, node_colors, num_rounds, num_iterations):
    """
    Run the simulation where nodes interact with their neighbors.
    
    Returns:
    --------
    dict: node_id -> total_wealth
    """
    node_wealth = {node: 0.0 for node in G.nodes()}
    
    print(f"\nRunning simulation: {num_rounds} rounds, {num_iterations} iterations per interaction...")
    
    for round_num in range(num_rounds):
        print(f"Round {round_num + 1}/{num_rounds}...", end=' ', flush=True)
        
        # Each node interacts with all its neighbors
        for node in G.nodes():
            neighbors = list(G.neighbors(node))
            
            for neighbor in neighbors:
                strategy1 = node_strategies[node]
                strategy2 = node_strategies[neighbor]
                
                payoff1, payoff2 = play_prisoners_dilemma(
                    strategy1, strategy2, num_iterations
                )
                
                node_wealth[node] += payoff1
                node_wealth[neighbor] += payoff2
        
        if (round_num + 1) % 2 == 0:
            print(f"Done")
    
    print("Simulation complete!\n")
    return node_wealth


def analyze_wealth_by_type(node_wealth, node_colors):
    """
    Analyze wealth distribution by strategy type.
    
    Returns:
    --------
    dict: color -> list of wealth values
    dict: color -> statistics dict
    """
    wealth_by_type = defaultdict(list)
    
    for node, wealth in node_wealth.items():
        color = node_colors[node]
        wealth_by_type[color].append(wealth)
    
    stats_by_type = {}
    for color, wealth_list in wealth_by_type.items():
        stats_by_type[color] = {
            'mean': np.mean(wealth_list),
            'median': np.median(wealth_list),
            'std': np.std(wealth_list),
            'min': np.min(wealth_list),
            'max': np.max(wealth_list),
            'count': len(wealth_list)
        }
    
    return wealth_by_type, stats_by_type


def visualize_wealth_distribution(wealth_by_type, stats_by_type):
    """Create visualizations of wealth distribution."""
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    colors_map = {'green': 'green', 'red': 'red', 'blue': 'blue', 'gray': 'gray'}
    
    # 1. Box plot by type
    ax1 = axes[0, 0]
    box_data = [wealth_by_type[color] for color in ['green', 'red', 'blue'] if color in wealth_by_type]
    box_labels = [color.upper() for color in ['green', 'red', 'blue'] if color in wealth_by_type]
    bp = ax1.boxplot(box_data, labels=box_labels, patch_artist=True)
    for patch, color in zip(bp['boxes'], ['green', 'red', 'blue'][:len(box_data)]):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax1.set_ylabel('Wealth')
    ax1.set_title('Wealth Distribution by Strategy Type')
    ax1.grid(True, alpha=0.3)
    
    # 2. Histogram overlay
    ax2 = axes[0, 1]
    for color in ['green', 'red', 'blue']:
        if color in wealth_by_type:
            ax2.hist(wealth_by_type[color], bins=30, alpha=0.6, 
                    label=f'{color.upper()} (n={stats_by_type[color]["count"]})',
                    color=color, edgecolor='black', linewidth=0.5)
    ax2.set_xlabel('Wealth')
    ax2.set_ylabel('Frequency')
    ax2.set_title('Wealth Distribution Histogram')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # 3. Bar chart of mean wealth
    ax3 = axes[1, 0]
    types = []
    means = []
    stds = []
    counts = []
    for color in ['green', 'red', 'blue']:
        if color in stats_by_type:
            types.append(color.upper())
            means.append(stats_by_type[color]['mean'])
            stds.append(stats_by_type[color]['std'])
            counts.append(stats_by_type[color]['count'])
    
    bars = ax3.bar(types, means, yerr=stds, capsize=5, 
                   color=['green', 'red', 'blue'][:len(types)], alpha=0.7, edgecolor='black')
    ax3.set_ylabel('Mean Wealth')
    ax3.set_title('Mean Wealth by Type')
    ax3.grid(True, alpha=0.3, axis='y')
    
    # Add count labels
    for bar, count in zip(bars, counts):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'n={count}', ha='center', va='bottom', fontsize=9)
    
    # 4. Statistics table
    ax4 = axes[1, 1]
    ax4.axis('off')
    
    table_data = []
    for color in ['green', 'red', 'blue']:
        if color in stats_by_type:
            stats = stats_by_type[color]
            table_data.append([
                color.upper(),
                f"{stats['count']}",
                f"{stats['mean']:.1f}",
                f"{stats['median']:.1f}",
                f"{stats['std']:.1f}",
                f"{stats['min']:.1f}",
                f"{stats['max']:.1f}"
            ])
    
    table = ax4.table(cellText=table_data,
                      colLabels=['Type', 'Count', 'Mean', 'Median', 'Std Dev', 'Min', 'Max'],
                      cellLoc='center',
                      loc='center',
                      bbox=[0, 0, 1, 1])
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 1.5)
    ax4.set_title('Wealth Statistics by Strategy Type', pad=20)
    
    plt.tight_layout()
    plt.savefig('small_world_pd_wealth_distribution.png', dpi=300, bbox_inches='tight')
    print("Visualization saved as 'small_world_pd_wealth_distribution.png'")
    plt.show()


def print_statistics(stats_by_type, wealth_by_type):
    """Print detailed statistics."""
    print("="*80)
    print("WEALTH DISTRIBUTION BY STRATEGY TYPE")
    print("="*80)
    print(f"\nNetwork: N={N}, k={K}, p={P}")
    print(f"Simulation: {NUM_ROUNDS} rounds, {NUM_ITERATIONS} iterations per interaction\n")
    
    for color in ['green', 'red', 'blue']:
        if color in stats_by_type:
            stats = stats_by_type[color]
            print(f"{color.upper()} Strategies ({stats['count']} nodes):")
            print(f"  Mean wealth:    {stats['mean']:.2f}")
            print(f"  Median wealth:  {stats['median']:.2f}")
            print(f"  Std deviation:  {stats['std']:.2f}")
            print(f"  Min wealth:     {stats['min']:.2f}")
            print(f"  Max wealth:     {stats['max']:.2f}")
            print()
    
    # Compare means
    if len(stats_by_type) >= 2:
        print("Comparison:")
        means = {color: stats_by_type[color]['mean'] for color in stats_by_type.keys()}
        sorted_means = sorted(means.items(), key=lambda x: x[1], reverse=True)
        for i, (color, mean) in enumerate(sorted_means):
            print(f"  {i+1}. {color.upper()}: {mean:.2f}")
    
    print("="*80 + "\n")


def main():
    """Main simulation function."""
    print("="*80)
    print("INTEGRATED SMALL-WORLD NETWORK + PRISONER'S DILEMMA SIMULATION")
    print("="*80)
    print(f"\nNetwork parameters: N={N}, k={K}, p={P}")
    print(f"Simulation parameters: {NUM_ROUNDS} rounds, {NUM_ITERATIONS} iterations per interaction")
    print("="*80)
    
    # Create small-world network
    print("\nCreating small-world network...")
    G = nx.watts_strogatz_graph(N, K, P)
    print(f"Network created: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    print(f"Network density: {nx.density(G):.4f}")
    
    # Create and assign strategies
    print("\nAssigning strategies to nodes...")
    all_strategies = create_all_strategies()
    node_strategies, node_colors = assign_strategies_to_nodes(G, all_strategies)
    
    # Count strategies by type
    type_counts = defaultdict(int)
    for color in node_colors.values():
        type_counts[color] += 1
    print(f"Strategy distribution: {dict(type_counts)}")
    
    # Run simulation
    node_wealth = run_network_simulation(G, node_strategies, node_colors, NUM_ROUNDS, NUM_ITERATIONS)
    
    # Analyze results
    print("Analyzing wealth distribution...")
    wealth_by_type, stats_by_type = analyze_wealth_by_type(node_wealth, node_colors)
    
    # Print statistics
    print_statistics(stats_by_type, wealth_by_type)
    
    # Visualize
    print("Creating visualizations...")
    visualize_wealth_distribution(wealth_by_type, stats_by_type)


if __name__ == "__main__":
    main()

