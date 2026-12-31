# DIPG Explorer
# Interactive scientific visualisation test

import numpy as np
import plotly.graph_objects as go

# Generate coordinates for a sphere
u = np.linspace(0, 2 * np.pi, 40)
v = np.linspace(0, np.pi, 40)

x = np.outer(np.cos(u), np.sin(v))
y = np.outer(np.sin(u), np.sin(v))
z = np.outer(np.ones_like(u), np.cos(v))

# Create our interactive 3D model
fig = go.Figure(data=[go.Surface(
    x=x,
    y=y,
    z=z,
    colorscale=[[0, "lavender"], [1, "purple"]],
    showscale=False
)])

fig.update_layout(
    title="DIPG Explorer - 3D Test",
    scene=dict(aspectmode="data")
)

# Open the visualisation in our browser
fig.show(renderer="browser")