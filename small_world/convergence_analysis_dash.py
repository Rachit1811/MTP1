"""
Convergence Analysis: Degree of Separation vs Network Size

This script analyzes how the degree of separation converges
as the number of nodes (N) increases, with fixed parameters.
Adjust FIXED_P and FIXED_K constants at the top to change parameters.
"""

import networkx as nx
import plotly.graph_objects as go
import dash
from dash import dcc, html, Input, Output, callback
import random
import numpy as np
import time

# Fixed network parameters - change these to modify the analysis
FIXED_K = 7  # Number of neighbors
FIXED_P = 0.15  # Rewiring probability


def create_small_world_network(n=100, k=4, p=0.1):
    """Create a Watts-Strogatz small-world network."""
    if n < 2:
        return None
    if k >= n:
        k = max(2, n - 1)
        if k % 2 != 0:
            k -= 1
    return nx.watts_strogatz_graph(n, k, p)


def calculate_degree_of_separation(G, num_trials=1000):
    """Calculate the average degree of separation."""
    if G is None or G.number_of_nodes() < 2:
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


def compute_convergence_data(n_min, n_max, n_step, k=FIXED_K, p=FIXED_P, num_trials=1000):
    """
    Compute degree of separation for different network sizes.
    
    Parameters:
    -----------
    n_min : int
        Minimum number of nodes
    n_max : int
        Maximum number of nodes
    n_step : int
        Step size for number of nodes
    k : int
        Number of neighbors (fixed)
    p : float
        Rewiring probability (fixed)
    num_trials : int
        Number of simulation trials per network
    
    Returns:
    --------
    tuple
        (n_values, degree_values, std_values) arrays
    """
    n_values = []
    degree_values = []
    std_values = []
    
    n_range = range(max(2, n_min), min(n_max + 1, 2001), n_step)
    
    for n in n_range:
        # Skip if k would be invalid
        if n <= k:
            continue
            
        try:
            G = create_small_world_network(n=n, k=k, p=p)
            if G is None:
                continue
                
            degree, path_lengths = calculate_degree_of_separation(G, num_trials=num_trials)
            
            if path_lengths:
                n_values.append(n)
                degree_values.append(degree)
                std_values.append(np.std(path_lengths))
        except Exception as e:
            print(f"Error at n={n}: {e}")
            continue
    
    return np.array(n_values), np.array(degree_values), np.array(std_values)


# Initialize Dash app
app = dash.Dash(__name__)
app.title = "Small-World Convergence Analysis"

# Define app layout
app.layout = html.Div([
    html.Div([
        html.H1("Small-World Network Convergence Analysis", 
                style={'textAlign': 'center', 'color': 'darkblue', 'marginBottom': '20px'}),
        html.P("Analyzing convergence of degree of separation with network size (N)",
               style={'textAlign': 'center', 'marginBottom': '10px'}),
        html.P(f"Fixed parameters: p = {FIXED_P}, k = {FIXED_K}",
               style={'textAlign': 'center', 'fontWeight': 'bold', 'color': 'darkgreen', 'marginBottom': '30px'})
    ]),
    
    html.Div([
        html.Div([
            html.Label('N Minimum:', style={'fontWeight': 'bold'}),
            dcc.Input(
                id='n-min-input',
                type='number',
                value=0,
                min=0,
                max=2000,
                style={'width': '100%', 'marginBottom': '10px'}
            ),
        ], style={'width': '24%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            html.Label('N Maximum:', style={'fontWeight': 'bold'}),
            dcc.Input(
                id='n-max-input',
                type='number',
                value=2000,
                min=10,
                max=2000,
                style={'width': '100%', 'marginBottom': '10px'}
            ),
        ], style={'width': '24%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            html.Label('N Step Size:', style={'fontWeight': 'bold'}),
            dcc.Input(
                id='n-step-input',
                type='number',
                value=10,
                min=1,
                max=100,
                style={'width': '100%', 'marginBottom': '10px'}
            ),
        ], style={'width': '24%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            html.Label('Trials per N:', style={'fontWeight': 'bold'}),
            dcc.Input(
                id='trials-input',
                type='number',
                value=500,
                min=100,
                max=5000,
                style={'width': '100%', 'marginBottom': '10px'}
            ),
        ], style={'width': '24%', 'display': 'inline-block', 'padding': '10px'}),
    ]),
    
    html.Div([
        html.Button('Run Analysis', id='run-button', n_clicks=0,
                   style={'width': '200px', 'height': '40px', 'fontSize': '16px', 
                          'backgroundColor': '#4CAF50', 'color': 'white', 
                          'border': 'none', 'borderRadius': '5px', 'cursor': 'pointer',
                          'margin': '20px auto', 'display': 'block'}),
        dcc.Loading(
            id="loading",
            type="default",
            children=html.Div(id="loading-output")
        ),
    ]),
    
    html.Div(id='status-output', 
             style={'textAlign': 'center', 'fontSize': '14px', 
                    'marginTop': '10px', 'marginBottom': '20px'}),
    
    dcc.Graph(id='convergence-graph', style={'height': '600px'}),
    
    html.Div(id='convergence-info',
             style={'marginTop': '20px', 'padding': '15px', 
                    'backgroundColor': '#f0f0f0', 'borderRadius': '5px',
                    'marginLeft': '20px', 'marginRight': '20px'}),
    
    html.Div([
        html.P("The plot shows how the degree of separation changes with network size.",
               style={'textAlign': 'center', 'marginTop': '20px', 'fontStyle': 'italic'})
    ])
], style={'padding': '20px', 'maxWidth': '1400px', 'margin': '0 auto'})


@callback(
    [Output('convergence-graph', 'figure'),
     Output('status-output', 'children'),
     Output('convergence-info', 'children'),
     Output('loading-output', 'children')],
    [Input('run-button', 'n_clicks')],
    [Input('n-min-input', 'value'),
     Input('n-max-input', 'value'),
     Input('n-step-input', 'value'),
     Input('trials-input', 'value')]
)
def update_convergence_plot(n_clicks, n_min, n_max, n_step, num_trials):
    """Update the convergence plot when button is clicked."""
    if n_clicks == 0:
        # Return empty figure on initial load
        fig = go.Figure()
        fig.update_layout(
            title="Click 'Run Analysis' to compute convergence data",
            xaxis_title="Number of Nodes (N)",
            yaxis_title="Degree of Separation",
            plot_bgcolor='white',
            height=600
        )
        return fig, "", "", ""
    
    # Validate inputs
    if n_min is None or n_max is None or n_step is None or num_trials is None:
        return go.Figure(), "Please fill in all fields", "", ""
    
    if n_min >= n_max:
        return go.Figure(), "N Minimum must be less than N Maximum", "", ""
    
    if n_step < 1:
        return go.Figure(), "Step size must be at least 1", "", ""
    
    # Compute convergence data
    start_time = time.time()
    n_values, degree_values, std_values = compute_convergence_data(
        n_min, n_max, n_step, k=FIXED_K, p=FIXED_P, num_trials=num_trials
    )
    elapsed_time = time.time() - start_time
    
    if len(n_values) == 0:
        return go.Figure(), "No valid data points computed. Try adjusting parameters.", "", ""
    
    # Create figure with main line
    fig = go.Figure()
    
    # Main line plot
    fig.add_trace(go.Scatter(
        x=n_values,
        y=degree_values,
        mode='lines+markers',
        name='Degree of Separation',
        line=dict(color='blue', width=2),
        marker=dict(size=6, color='blue'),
        error_y=dict(
            type='data',
            array=std_values,
            visible=True,
            color='lightblue',
            thickness=1
        )
    ))
    
    # Add convergence indicator (moving average or trend line)
    if len(n_values) > 5:
        # Calculate moving average for last 20% of points
        window_size = max(3, len(n_values) // 5)
        moving_avg = []
        moving_avg_x = []
        for i in range(window_size, len(degree_values)):
            window = degree_values[i-window_size:i]
            moving_avg.append(np.mean(window))
            moving_avg_x.append(n_values[i])
        
        if moving_avg:
            fig.add_trace(go.Scatter(
                x=moving_avg_x,
                y=moving_avg,
                mode='lines',
                name='Moving Average (convergence)',
                line=dict(color='red', width=2, dash='dash')
            ))
    
    # Update layout
    fig.update_layout(
        title=dict(
            text=f'Degree of Separation vs Network Size (N)<br>'
                 f'Fixed: p={FIXED_P}, k={FIXED_K} | Trials per N: {num_trials}',
            x=0.5,
            font=dict(size=16)
        ),
        xaxis_title="Number of Nodes (N)",
        yaxis_title="Degree of Separation (Average Shortest Path Length)",
        plot_bgcolor='white',
        hovermode='x unified',
        height=600,
        legend=dict(x=0.02, y=0.98, bgcolor='rgba(255,255,255,0.8)')
    )
    
    # Calculate convergence statistics
    convergence_text = []
    if len(degree_values) > 10:
        # Compare first 20% and last 20%
        first_portion = int(len(degree_values) * 0.2)
        last_portion = int(len(degree_values) * 0.2)
        
        first_avg = np.mean(degree_values[:first_portion])
        last_avg = np.mean(degree_values[-last_portion:])
        change = abs(last_avg - first_avg)
        change_pct = (change / first_avg * 100) if first_avg > 0 else 0
        
        convergence_text.append(
            html.H4("Convergence Analysis", style={'color': 'darkblue'})
        )
        convergence_text.append(
            html.P(f"Initial average (first 20%): {first_avg:.4f}")
        )
        convergence_text.append(
            html.P(f"Final average (last 20%): {last_avg:.4f}")
        )
        convergence_text.append(
            html.P(f"Absolute change: {change:.4f} ({change_pct:.2f}%)",
                   style={'fontWeight': 'bold', 
                          'color': 'green' if change_pct < 5 else 'orange' if change_pct < 15 else 'red'})
        )
        convergence_text.append(
            html.P(f"Current value at N={n_values[-1]}: {degree_values[-1]:.4f}")
        )
    
    convergence_text.append(html.P(f"Total computation time: {elapsed_time:.2f} seconds"))
    convergence_text.append(
        html.P(f"Data points: {len(n_values)} (N from {n_values[0]} to {n_values[-1]})")
    )
    
    status_msg = f"Analysis complete! Computed {len(n_values)} data points in {elapsed_time:.2f} seconds."
    
    return fig, status_msg, html.Div(convergence_text), ""


def main():
    """Run the Dash app."""
    print("="*70)
    print("SMALL-WORLD NETWORK CONVERGENCE ANALYSIS")
    print("="*70)
    print("\nStarting web server...")
    print("The app will open in your default web browser.")
    print("If it doesn't, navigate to: http://127.0.0.1:8051")
    print("\nClose the server with Ctrl+C when done.")
    print("="*70 + "\n")
    
    app.run(debug=True, port=8051)


if __name__ == "__main__":
    main()

