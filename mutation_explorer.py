# DIPG Explorer - H3 K27M Mutation
# Interactive educational sequence model

import plotly.graph_objects as go
from learning_mode import get_explanation
import textwrap

def wrapped_explanation(topic, mode):
    return "<br>".join(
        textwrap.wrap(get_explanation(topic, mode), width=65)
    )
positions = [24, 25, 26, 27, 28, 29, 30]

normal = ["A", "A", "R", "K", "S", "A", "P"]
mutated = ["A", "A", "R", "M", "S", "A", "P"]

normal_colors = [
    "gray", "gray", "gray", "mediumpurple",
    "gray", "gray", "gray"
]

mutated_colors = [
    "gray", "gray", "gray", "coral",
    "gray", "gray", "gray"
]

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=positions,
    y=[0] * 7,
    mode="lines+markers+text",
    text=normal,
    textposition="middle center",
    textfont=dict(size=20, color="white"),
    marker=dict(size=45, color=normal_colors),
    line=dict(color="white", width=3),
    hovertemplate=(
        "Position: %{x}<br>"
        "Amino acid: %{text}"
        "<extra></extra>"
    )
))

fig.update_layout(
    title="Normal Histone H3 - Lysine at Position 27",
    paper_bgcolor="#151520",
    plot_bgcolor="#151520",
    font=dict(color="white"),
    
    xaxis=dict(
        tickmode="array",
        tickvals=positions,
        showticklabels=False,
        range=[23, 31],
        showgrid=False,
        zeroline=False
    ),

    yaxis=dict(
        visible=False,
        range=[-1, 1]
    ),
        updatemenus=[dict(
        type="buttons",
        direction="right",
                x=0.5,
        y=1.02,
        xanchor="center",
        yanchor="bottom",
        bgcolor="#E6DDF5",
bordercolor="#B69AFF",
borderwidth=5,
font=dict(color="black", size=18),
        buttons=[
            dict(
                label="Normal H3",
                method="update",
                args=[
                    {
                        "text": [normal],
                        "marker.color": [normal_colors]
                    },
                    {
                        "title": "Normal H3 - Lysine (K)"
                    }
                ]
            ),
            dict(
                label="H3 K27M",
                method="update",
                args=[
                    {
                        "text": [mutated],
                        "marker.color": [mutated_colors]
                    },
                    {
                        "title": "Mutated H3 - Methionine (M)"
                    }
                ]
            )
        ]
    )]
)
fig.add_annotation(
    x=0.5,
    y=0.2,
    xref="paper",
    yref="paper",
        text=(
        "<b>Why does K27M matter?</b><br>"
        + get_explanation("k27m", "beginner")
    ),
    showarrow=False,
    font=dict(size=14, color="white"),
    align="center"
)# Add independent learning-mode controls

fig.update_layout(
    updatemenus=[
        fig.layout.updatemenus[0],
        dict(
            type="buttons",
            direction="right",
            x=0.5,
            y=0.85,
            xanchor="center",
            bgcolor="#FFFFFF",
bordercolor="#B69AFF",
borderwidth=5,
font=dict(color="black", size=18),
active=0,
showactive=True,
            
            
            
            buttons=[
                dict(
                    label="Beginner mode",
                    method="relayout",
                    args=[{
                        "annotations[0].text":
                        "<b>Why does K27M matter?</b><br>"
                        + wrapped_explanation("k27m", "beginner")
                    }]
                ),
                dict(
                    label="Scientific mode",
                    method="relayout",
                    args=[{
                        "annotations[0].text":
                        "<b>Why does K27M matter?</b><br>"
                        + wrapped_explanation("k27m", "scientific")
                    }]
                )
            ]
        )
    ]
)

# Heading for protein sequence selection
fig.add_annotation(
    x=0.5,
    y=1.15,
    xref="paper",
    yref="paper",
    text="<b>1. Choose a protein sequence</b>",
    showarrow=False,
    font=dict(size=18, color="#B69AFF")
)

# Heading for learning level selection
fig.add_annotation(
    x=0.5,
    y=0.96,
    xref="paper",
    yref="paper",
    text="<b>2. Choose your learning level</b>",
    showarrow=False,
    font=dict(size=18, color="#B69AFF")
)

# Display position numbers directly below each amino acid
for position in positions:
    fig.add_annotation(
        x=position,
        y=-0.18,
        xref="x",
        yref="y",
        text=str(position),
        showarrow=False,
        font=dict(
            size=16,
            color="#B69AFF" if position == 27 else "white"
        )
    )



# Position the main title above the selection controls
fig.update_layout(
    title=dict(
        text="Understanding the H3 K27M Mutation",
        x=0.5,
        y=0.98,
        xref="container",
        yref="container",
        xanchor="center",
        yanchor="top",
        font=dict(size=22, color="white")
    ),
    margin=dict(t=180, b=40, l=40, r=40)
)



# Clarify the scope of the educational sequence model
fig.add_annotation(
    x=0.5,
    y=-0.08,
    xref="paper",
    yref="paper",
    text=(
        "Simplified representation of histone H3 residues 24-30.<br>"
        "Only a short section of the protein is shown."
    ),
    showarrow=False,
    font=dict(size=14, color="white"),
    align="center"
)

fig.update_layout(margin=dict(b=100))

fig.write_html("mutation_prototype.html")
fig.show(renderer="browser") 