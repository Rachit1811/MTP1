"""
Small-World Phenomenon Simulation using NetworkX and Plotly

This is an enhanced version with Plotly for better interactive visualization.
The nodes are arranged on the circumference of a circle, making it easier
to see the network structure and rewiring effects.
"""

import networkx as nx
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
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


def create_plotly_network_visualization(G, pos, degree_of_separation, stats_dict):
    """
    Create an interactive Plotly visualization of the network.
    
    Parameters:
    -----------
    G : networkx.Graph
        The network graph
    pos : dict
        Dictionary mapping node IDs to (x, y) positions
    degree_of_separation : float
        Average degree of separation
    stats_dict : dict
        Dictionary containing network statistics
    
    Returns:
    --------
    plotly.graph_objects.Figure
        Interactive Plotly figure
    """
    # Extract edge coordinates
    edge_x = []
    edge_y = []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])
    
    # Extract node coordinates
    node_x = [pos[node][0] for node in G.nodes()]
    node_y = [pos[node][1] for node in G.nodes()]
    
    # Create edge trace
    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=0.5, color='#888'),
        hoverinfo='none',
        mode='lines'
    )
    
    # Create node trace
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers',
        hoverinfo='text',
        marker=dict(
            showscale=False,
            colorscale='Blues',
            reversescale=True,
            color=[],
            size=10,
            colorbar=dict(
                thickness=15,
                xanchor="left",
                titleside="right"
            ),
            line=dict(width=2, color='darkblue')
        ),
        text=[f'Node {i}' for i in G.nodes()]
    )
    
    # Create figure
    fig = go.Figure(
        data=[edge_trace, node_trace],
        layout=go.Layout(
            title=dict(
                text=f'Watts-Strogatz Small-World Network<br>'
                     f'N={stats_dict["nodes"]}, k={stats_dict["k"]}, p={stats_dict["p"]:.2f} | '
                     f'<b>Degree of Separation: {degree_of_separation:.3f}</b>',
                x=0.5,
                font=dict(size=16)
            ),
            titlefont_size=16,
            showlegend=False,
            hovermode='closest',
            margin=dict(b=20, l=5, r=5, t=80),
            annotations=[
                dict(
                    text=(
                        f"Edges: {stats_dict['edges']}<br>"
                        f"Avg Path Length: {degree_of_separation:.3f}<br>"
                        f"Min: {stats_dict.get('min_path', 'N/A')}, "
                        f"Max: {stats_dict.get('max_path', 'N/A')}<br>"
                        f"Trials: {stats_dict.get('trials', 0)}"
                    ),
                    showarrow=False,
                    xref="paper", yref="paper",
                    x=0.005, y=0.005,
                    xanchor="left", yanchor="bottom",
                    bgcolor="rgba(255, 255, 255, 0.8)",
                    bordercolor="gray",
                    borderwidth=1,
                    font=dict(size=11)
                )
            ],
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white'
        )
    )
    
    return fig


def create_interactive_app():
    """
    Create an interactive Plotly Dash-like interface.
    Note: This creates a static figure that you can update manually.
    For fully interactive sliders with Plotly, consider using Dash.
    """
    # Default parameters
    n = 100
    k = 4
    p = 0.1
    num_trials = 1000
    
    print("="*70)
    print("PLOTLY-BASED SMALL-WORLD NETWORK VISUALIZATION")
    print("="*70)
    print("\nThis creates a static interactive visualization.")
    print("For fully interactive sliders, run the matplotlib version or install Dash.")
    print("="*70 + "\n")
    
    # Create network
    G = create_small_world_network(n=n, k=k, p=p)
    pos = get_circular_positions(G)
    degree_of_separation, path_lengths = calculate_degree_of_separation(G, num_trials=num_trials)
    
    # Prepare statistics
    stats_dict = {
        'nodes': G.number_of_nodes(),
        'edges': G.number_of_edges(),
        'k': k,
        'p': p,
        'trials': len(path_lengths),
        'min_path': min(path_lengths) if path_lengths else 'N/A',
        'max_path': max(path_lengths) if path_lengths else 'N/A'
    }
    
    # Create visualization
    fig = create_plotly_network_visualization(G, pos, degree_of_separation, stats_dict)
    
    # Show the figure
    fig.show()
    
    return fig


def main():
    """
    Main function to run the Plotly-based visualization.
    """
    fig = create_interactive_app()
    
    # Optionally save as HTML
    print("\nSaving visualization as HTML file...")
    fig.write_html("small_world_network_plotly.html")
    print("Saved as 'small_world_network_plotly.html'")
    print("\nYou can open this file in a web browser for interactive viewing.")


if __name__ == "__main__":
    main()

