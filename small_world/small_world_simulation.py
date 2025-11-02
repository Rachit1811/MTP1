"""
Small-World Phenomenon Simulation using NetworkX

This script simulates the small-world network phenomenon using a
Watts-Strogatz small-world network model with interactive controls.
It demonstrates how messages can be passed efficiently through a network
even with sparse connections.
"""

import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import random
import numpy as np


def create_small_world_network(n=100, k=4, p=0.1):
    """
    Create a Watts-Strogatz small-world network.
    
    Parameters:
    -----------
    n : int
        Number of nodes in the network (default: 100)
    k : int
        Number of nearest neighbors each node is connected to (default: 4)
    p : float
        Rewiring probability (default: 0.1)
    
    Returns:
    --------
    networkx.Graph
        A Watts-Strogatz small-world graph
    """
    # Ensure k is even and less than n
    if k >= n:
        k = max(2, n - 1)
        if k % 2 != 0:
            k -= 1
    
    # Create a Watts-Strogatz small-world graph
    G = nx.watts_strogatz_graph(n, k, p)
    
    return G


def calculate_degree_of_separation(G, num_trials=1000):
    """
    Calculate the average degree of separation (average shortest path length).
    
    Parameters:
    -----------
    G : networkx.Graph
        The network graph
    num_trials : int
        Number of random pairs to test (default: 1000)
    
    Returns:
    --------
    float
        Average degree of separation (average shortest path length)
    list
        List of path lengths for all trials
    """
    if G.number_of_nodes() < 2:
        return 0.0, []
    
    nodes = list(G.nodes())
    path_lengths = []
    
    # Limit trials if network is small
    max_trials = min(num_trials, len(nodes) * (len(nodes) - 1))
    trials_performed = 0
    attempts = 0
    max_attempts = max_trials * 10  # Prevent infinite loop
    
    # Perform multiple trials
    while trials_performed < max_trials and attempts < max_attempts:
        attempts += 1
        # Randomly select source and target nodes
        source = random.choice(nodes)
        target = random.choice(nodes)
        
        # Skip if source and target are the same
        if source == target:
            continue
        
        # Check if a path exists between source and target
        if nx.has_path(G, source, target):
            # Calculate shortest path length
            path_length = nx.shortest_path_length(G, source, target)
            path_lengths.append(path_length)
            trials_performed += 1
    
    # Calculate average path length (degree of separation)
    if path_lengths:
        avg_degree_of_separation = np.mean(path_lengths)
    else:
        avg_degree_of_separation = 0.0
    
    return avg_degree_of_separation, path_lengths


def get_circular_positions(G):
    """
    Generate circular positions for nodes arranged on the circumference of a circle.
    
    Parameters:
    -----------
    G : networkx.Graph
        The network graph
    
    Returns:
    --------
    dict
        Dictionary mapping node IDs to (x, y) positions on a circle
    """
    # Use NetworkX's circular layout which arranges nodes on a circle
    pos = nx.circular_layout(G)
    
    return pos


class InteractiveSmallWorld:
    """
    Interactive small-world network visualization with sliders.
    """
    
    def __init__(self):
        # Default parameters
        self.n = 100  # Number of nodes
        self.k = 4    # Number of neighbors
        self.p = 0.1  # Rewiring probability
        self.num_trials = 1000  # Number of simulation trials
        
        # Create initial network
        self.G = None
        self.pos = None
        self.degree_of_separation = 0.0
        
        # Setup the figure
        self.setup_figure()
        
        # Create initial network and visualization
        self.update_network()
        
    def setup_figure(self):
        """Setup the matplotlib figure with sliders."""
        # Create figure with space for sliders
        self.fig, self.ax = plt.subplots(figsize=(14, 10))
        plt.subplots_adjust(bottom=0.35, left=0.1, right=0.95, top=0.9)
        
        # Create slider axes
        ax_nodes = plt.axes([0.15, 0.25, 0.7, 0.03])
        ax_neighbors = plt.axes([0.15, 0.20, 0.7, 0.03])
        ax_rewiring = plt.axes([0.15, 0.15, 0.7, 0.03])
        ax_trials = plt.axes([0.15, 0.10, 0.7, 0.03])
        
        # Create sliders
        self.slider_nodes = Slider(
            ax_nodes, 'Nodes (N)', 0, 2000, valinit=self.n, 
            valstep=1, valfmt='%d'
        )
        self.slider_neighbors = Slider(
            ax_neighbors, 'Neighbors (k)', 2, 20, valinit=self.k, 
            valstep=2, valfmt='%d'
        )
        self.slider_rewiring = Slider(
            ax_rewiring, 'Rewiring Probability (p)', 0.0, 1.0, 
            valinit=self.p, valstep=0.01, valfmt='%.2f'
        )
        self.slider_trials = Slider(
            ax_trials, 'Simulation Trials', 100, 5000, valinit=self.num_trials, 
            valstep=100, valfmt='%d'
        )
        
        # Connect slider events to update function
        self.slider_nodes.on_changed(self.on_slider_change)
        self.slider_neighbors.on_changed(self.on_slider_change)
        self.slider_rewiring.on_changed(self.on_slider_change)
        self.slider_trials.on_changed(self.on_slider_change)
        
    def on_slider_change(self, val):
        """Handle slider value changes."""
        # Update parameters
        self.n = int(self.slider_nodes.val)
        self.k = int(self.slider_neighbors.val)
        self.p = self.slider_rewiring.val
        self.num_trials = int(self.slider_trials.val)
        
        # Ensure k is even and less than n
        if self.k >= self.n:
            self.k = max(2, self.n - 1)
            if self.k % 2 != 0:
                self.k -= 1
            self.slider_neighbors.set_val(self.k)
        
        # Update network and visualization
        self.update_network()
        
    def update_network(self):
        """Update the network and redraw the visualization."""
        try:
            # Create new network
            self.G = create_small_world_network(n=self.n, k=self.k, p=self.p)
            
            # Generate circular positions (nodes arranged on circumference of a circle)
            self.pos = get_circular_positions(self.G)
            
            # Calculate degree of separation
            self.degree_of_separation, path_lengths = calculate_degree_of_separation(
                self.G, num_trials=self.num_trials
            )
            
            # Clear and redraw
            self.ax.clear()
            
            # Draw edges
            nx.draw_networkx_edges(
                self.G, self.pos, ax=self.ax, 
                alpha=0.2, width=0.5, edge_color='gray'
            )
            
            # Draw nodes
            nx.draw_networkx_nodes(
                self.G, self.pos, ax=self.ax,
                node_color='lightblue', 
                node_size=200, alpha=0.8, edgecolors='darkblue', linewidths=1
            )
            
            # Title with parameters and degree of separation
            title = (f'Watts-Strogatz Small-World Network\n'
                    f'N={self.G.number_of_nodes()}, k={self.k}, p={self.p:.2f} | '
                    f'Degree of Separation: {self.degree_of_separation:.3f}')
            self.ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
            
            # Add statistics text box
            if path_lengths:
                stats_text = (
                    f'Edges: {self.G.number_of_edges()}\n'
                    f'Avg Path Length: {self.degree_of_separation:.3f}\n'
                    f'Min: {min(path_lengths)}, Max: {max(path_lengths)}\n'
                    f'Trials: {len(path_lengths)}'
                )
            else:
                stats_text = 'Network too sparse or disconnected'
            
            self.ax.text(
                0.02, 0.98, stats_text,
                transform=self.ax.transAxes,
                fontsize=10,
                verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5)
            )
            
            self.ax.axis('off')
            # Circular layout uses coordinates in [-1, 1] range, add some padding
            self.ax.set_xlim(-1.2, 1.2)
            self.ax.set_ylim(-1.2, 1.2)
            self.ax.set_aspect('equal')
            
            # Refresh the figure
            self.fig.canvas.draw_idle()
            
        except Exception as e:
            print(f"Error updating network: {e}")
    
    def show(self):
        """Display the interactive plot."""
        plt.show()


def main():
    """
    Main function to run the interactive small-world phenomenon simulation.
    """
    print("="*70)
    print("INTERACTIVE SMALL-WORLD NETWORK SIMULATION")
    print("="*70)
    print("\nUse the sliders to adjust network parameters:")
    print("  - Nodes (N): Number of nodes in the network")
    print("  - Neighbors (k): Number of connections per node")
    print("  - Rewiring Probability (p): Probability of rewiring edges")
    print("  - Simulation Trials: Number of random pairs to test")
    print("\nThe 'Degree of Separation' shows the average shortest path length.")
    print("="*70 + "\n")
    
    # Create and show interactive visualization
    app = InteractiveSmallWorld()
    app.show()


if __name__ == "__main__":
    main()
