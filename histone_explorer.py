# DIPG Explorer - Molecular Biology
# Simplified educational nucleosome model

import math
import plotly.graph_objects as go

fig = go.Figure()

histones = ["H2A", "H2B", "H3", "H4"]

colors = {
    "H2A": "skyblue",
    "H2B": "lightgreen",
    "H3": "mediumpurple",
    "H4": "orange"
}

for layer in range(2):
    for i, histone in enumerate(histones):
        angle = i * math.pi / 2

        x = math.cos(angle)
        y = math.sin(angle)
        z = layer * 1.5

        fig.add_trace(go.Scatter3d(
            x=[x],
            y=[y],
            z=[z],
            mode="markers+text",
            text=[histone],
            textposition="top center",
            marker=dict(
                size=35,
                color=colors[histone]
            ),
            name=histone,
                        hovertemplate=(
                "<b>Histone H3</b><br><br>"
                "Helps package DNA and regulate gene activity.<br>"
                "Position 27 normally contains lysine (K).<br>"
                "K27M replaces lysine with methionine (M).<br>"
                "This mutation is associated with DIPG."
                "<extra></extra>"
                if histone == "H3"
                else f"<b>Histone {histone}</b>"
                "<extra></extra>"
            ),
            showlegend=False
        ))
# Create DNA wrapping around the histone core

dna_x = []
dna_y = []
dna_z = []

radius = 2.2
turns = 1.65
points = 300

for i in range(points):
    t = i / (points - 1)
    angle = t * turns * 2 * math.pi

    dna_x.append(radius * math.cos(angle))
    dna_y.append(radius * math.sin(angle))
    dna_z.append(-0.5 + 2.5 * t)

fig.add_trace(go.Scatter3d(
    x=dna_x,
    y=dna_y,
    z=dna_z,
    mode="lines",
    line=dict(
        color="cyan",
        width=9
    ),
    name="DNA",
       
    hovertemplate=(
        "<b>DNA</b><br>"
        "Carries genetic information.<br>"
        "Wraps around histone proteins.<br>"
        "Helps package DNA inside the nucleus."
        "<extra></extra>"
    )
))



fig.update_layout(
    title="DIPG Explorer - Histone Core",
    paper_bgcolor="#151520",
    font=dict(color="white"),
    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        aspectmode="cube",
        bgcolor="#151520"
    ),
    margin=dict(b=100),
    annotations=[
        dict(
            text=(
                "Simplified educational model of a nucleosome.<br>"
                "Protein shapes and DNA representation are schematic and not to scale."
            ),
            x=0.5,
            y=-0.08,
            xref="paper",
            yref="paper",
            showarrow=False,
            font=dict(size=14, color="white"),
            align="center"
        )
    ]
)


fig.write_html("histone_prototype.html")
fig.show(renderer="browser")