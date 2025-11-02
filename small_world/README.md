# Small-World Network Simulation

This project simulates the "small-world phenomenon" using Watts-Strogatz small-world networks. The nodes are arranged on the circumference of a circle for clear visualization, and you can interactively explore how network parameters affect the degree of separation.

## Features

- **Circular Layout**: Nodes arranged on the circumference of a circle for clear visualization
- **Interactive Sliders**: Adjust network parameters in real-time
- **Degree of Separation**: Calculate and display the average shortest path length
- **Multiple Visualization Options**: Choose from matplotlib, Plotly, or Dash interfaces

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Scripts

### 1. `small_world_simulation.py` (Matplotlib Version)
**Recommended for: Desktop applications with matplotlib**

- Uses matplotlib with interactive sliders
- Works offline, no web server required
- Good for static presentations

**Run:**
```bash
python small_world_simulation.py
```

### 2. `small_world_simulation_plotly.py` (Plotly Version)
**Recommended for: Static interactive visualizations**

- Uses Plotly for interactive web-based visualization
- Can be saved as HTML and opened in any browser
- Hover over nodes for details
- No sliders (static visualization)

**Run:**
```bash
python small_world_simulation_plotly.py
```

### 3. `small_world_simulation_dash.py` (Dash Version) ⭐ **RECOMMENDED**
**Recommended for: Best interactive experience**

- Full web-based interface with real-time sliders
- Most responsive and user-friendly
- Opens in your web browser automatically
- Best for exploring parameter effects

**Run:**
```bash
python small_world_simulation_dash.py
```

Then open your browser to: `http://127.0.0.1:8050`

## Network Parameters

- **N (Nodes)**: Number of nodes in the network (20-200)
- **k (Neighbors)**: Number of connections each node has to its nearest neighbors (2-20)
- **p (Rewiring Probability)**: Probability of rewiring edges (0.0-1.0)
  - `p = 0`: Regular ring lattice (high clustering, long paths)
  - `p = 0.1`: Small-world network (high clustering, short paths)
  - `p = 1.0`: Random network (low clustering, short paths)
- **Simulation Trials**: Number of random node pairs to test for path length calculation

## Degree of Separation

The **degree of separation** is the average shortest path length between random node pairs in the network. It demonstrates the "six degrees of separation" phenomenon:

- Lower values indicate nodes are closer together (fewer steps to connect)
- Higher values indicate nodes are farther apart (more steps needed)

## Visualization Tools Comparison

| Feature | Matplotlib | Plotly | Dash |
|---------|-----------|--------|------|
| Interactive Sliders | ✅ | ❌ | ✅ |
| Web-based | ❌ | ✅ | ✅ |
| Offline | ✅ | ✅ | ❌* |
| Real-time Updates | ✅ | ❌ | ✅ |
| Best for Exploration | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |

*Dash requires a web server, but runs locally

## Understanding the Small-World Phenomenon

The Watts-Strogatz model demonstrates how networks can have both:
1. **High clustering** (nodes form tight communities)
2. **Short path lengths** (any two nodes are connected by few steps)

This is achieved by starting with a regular ring lattice (high clustering) and randomly rewiring a small fraction of edges (creating shortcuts that reduce path length).

## Output

All scripts display:
- Visual network with nodes on a circle
- Degree of separation value
- Network statistics (edges, path length range, etc.)

The Dash version updates these in real-time as you adjust sliders!

