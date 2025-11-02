"""
Small-World Phenomenon Simulation using NetworkX and Plotly Dash

This version provides a fully interactive web-based interface with sliders
that update the network visualization in real-time. Nodes are arranged
on the circumference of a circle for clear visualization.
"""

import networkx as nx
import plotly.graph_objects as go
import dash
from dash import dcc, html, Input, Output, callback
import random
import numpy as np


def create_small_world_network(n=100, k=4, p=0.1):
    """Create a Watts-Strogatz small-world network."""
    if k >= n:
        k = max(2, n - 1)
        if k % 2 != 0:
            k -= 1
    return nx.watts_strogatz_graph(n, k, p)


def calculate_degree_of_separation(G, num_trials=1000):
    """Calculate the average degree of separation."""
    if G.number_of_nodes() < 2:
        return 0.0, []
    
    nodes = list(G.nodes())
    path_lengths = []
    max_trials = min(num_trials, len(nodes) * (len(nodes) - 1))
    trials_performed = 0
    attempts = 0
    max_attempts = max_trials * 10
    
    while trials_performed < max_trials and attempts < max_attempts:
        attempts += 1
        source = random.choice(nodes)
        target = random.choice(nodes)
        
        if source == target:
            continue
        
        if nx.has_path(G, source, target):
            path_length = nx.shortest_path_length(G, source, target)
            path_lengths.append(path_length)
            trials_performed += 1
    
    avg_degree = np.mean(path_lengths) if path_lengths else 0.0
    return avg_degree, path_lengths


def create_network_figure(n, k, p, num_trials):
    """Create the network visualization figure."""
    # Create network
    G = create_small_world_network(n=n, k=k, p=p)
    
    # Get circular positions
    pos = nx.circular_layout(G)
    
    # Calculate degree of separation
    degree_of_separation, path_lengths = calculate_degree_of_separation(G, num_trials=num_trials)
    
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
            size=12,
            color='lightblue',
            line=dict(width=2, color='darkblue')
        ),
        text=[f'Node {i}' for i in G.nodes()]
    )
    
    # Prepare statistics
    stats_text = (
        f"Nodes: {G.number_of_nodes()}<br>"
        f"Edges: {G.number_of_edges()}<br>"
        f"Avg Path Length: {degree_of_separation:.3f}<br>"
    )
    if path_lengths:
        stats_text += (
            f"Min: {min(path_lengths)}, Max: {max(path_lengths)}<br>"
            f"Trials: {len(path_lengths)}"
        )
    
    # Create figure
    fig = go.Figure(
        data=[edge_trace, node_trace],
        layout=go.Layout(
            title=dict(
                text=f'Watts-Strogatz Small-World Network<br>'
                     f'<b>Degree of Separation: {degree_of_separation:.3f}</b>',
                x=0.5,
                font=dict(size=18, color='darkblue')
            ),
            showlegend=False,
            hovermode='closest',
            margin=dict(b=20, l=5, r=5, t=100),
            annotations=[
                dict(
                    text=stats_text,
                    showarrow=False,
                    xref="paper", yref="paper",
                    x=0.02, y=0.98,
                    xanchor="left", yanchor="top",
                    bgcolor="rgba(255, 255, 255, 0.9)",
                    bordercolor="gray",
                    borderwidth=1,
                    borderpad=10,
                    font=dict(size=11)
                )
            ],
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, scaleanchor="y", scaleratio=1),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white',
            height=700
        )
    )
    
    return fig, degree_of_separation


# Initialize Dash app
app = dash.Dash(__name__)
app.title = "Small-World Network Simulation"

# Define app layout
app.layout = html.Div([
    html.Div([
        html.H1("Small-World Network Simulation", 
                style={'textAlign': 'center', 'color': 'darkblue', 'marginBottom': '20px'}),
        html.P("Adjust the sliders below to explore how network parameters affect the degree of separation.",
               style={'textAlign': 'center', 'marginBottom': '30px'})
    ]),
    
    html.Div([
        html.Div([
            html.Label('Number of Nodes (N):', style={'fontWeight': 'bold'}),
            dcc.Slider(
                id='nodes-slider',
                min=0,
                max=2000,
                step=10,
                value=100,
                marks={i: str(i) for i in range(0, 2001, 400)},
                tooltip={"placement": "bottom", "always_visible": True}
            ),
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            html.Label('Neighbors (k):', style={'fontWeight': 'bold'}),
            dcc.Slider(
                id='neighbors-slider',
                min=2,
                max=20,
                step=2,
                value=4,
                marks={i: str(i) for i in range(2, 21, 4)},
                tooltip={"placement": "bottom", "always_visible": True}
            ),
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'float': 'right'}),
    ]),
    
    html.Div([
        html.Div([
            html.Label('Rewiring Probability (p):', style={'fontWeight': 'bold'}),
            dcc.Slider(
                id='rewiring-slider',
                min=0.0,
                max=1.0,
                step=0.01,
                value=0.1,
                marks={i/10: f'{i/10:.1f}' for i in range(0, 11, 2)},
                tooltip={"placement": "bottom", "always_visible": True}
            ),
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            html.Label('Simulation Trials:', style={'fontWeight': 'bold'}),
            dcc.Slider(
                id='trials-slider',
                min=100,
                max=5000,
                step=100,
                value=1000,
                marks={i: str(i) for i in range(100, 5001, 1000)},
                tooltip={"placement": "bottom", "always_visible": True}
            ),
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'float': 'right'}),
    ], style={'marginTop': '20px'}),
    
    html.Div(id='degree-output', 
             style={'textAlign': 'center', 'fontSize': '24px', 'fontWeight': 'bold', 
                    'color': 'darkblue', 'marginTop': '20px', 'marginBottom': '20px'}),
    
    dcc.Graph(id='network-graph', style={'height': '700px'}),
    
    html.Div([
        html.P("The degree of separation (average shortest path length) measures how many steps "
               "it takes on average to get from one node to another in the network.",
               style={'textAlign': 'center', 'marginTop': '20px', 'fontStyle': 'italic'})
    ])
], style={'padding': '20px', 'maxWidth': '1400px', 'margin': '0 auto'})


@callback(
    [Output('network-graph', 'figure'),
     Output('degree-output', 'children')],
    [Input('nodes-slider', 'value'),
     Input('neighbors-slider', 'value'),
     Input('rewiring-slider', 'value'),
     Input('trials-slider', 'value')]
)
def update_network(n, k, p, num_trials):
    """Update the network visualization when sliders change."""
    # Ensure k is valid
    if k >= n:
        k = max(2, n - 1)
        if k % 2 != 0:
            k -= 1
    
    # Create figure
    fig, degree_of_separation = create_network_figure(n, k, p, num_trials)
    
    # Create output text
    output_text = f"Degree of Separation: {degree_of_separation:.3f}"
    
    return fig, output_text


def main():
    """Run the Dash app."""
    print("="*70)
    print("DASH-BASED INTERACTIVE SMALL-WORLD NETWORK SIMULATION")
    print("="*70)
    print("\nStarting web server...")
    print("The app will open in your default web browser.")
    print("If it doesn't, navigate to: http://127.0.0.1:8050")
    print("\nClose the server with Ctrl+C when done.")
    print("="*70 + "\n")
    
    app.run(debug=True, port=8050)


if __name__ == "__main__":
    main()

