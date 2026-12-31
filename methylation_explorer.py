
# DIPG Explorer - Histone Methylation
import plotly.graph_objects as go

fig = go.Figure()

# Represent histone H3 and its amino acid
fig.add_trace(go.Scatter(
    x=[1, 3],
    y=[0, 0],
    mode="lines+markers+text",
    text=["H3", "K"],
    textposition="middle center",
    textfont=dict(size=20, color="black"),
    marker=dict(
        size=[85, 50],
        color=["#9675CE", "#B69AFF"]
    ),
    line=dict(color="#B69AFF", width=5),
    hovertext=[
        "Histone H3 helps package DNA.",
        "Lysine at position 27."
    ],
    hoverinfo="text"
))

fig.update_layout(
    title="Understanding Histone Methylation",
    paper_bgcolor="#151520",
    plot_bgcolor="#151520",
    font=dict(color="white"),
    xaxis=dict(visible=False, range=[0, 6]),
    yaxis=dict(visible=False, range=[-2, 2]),
    showlegend=False,
    margin=dict(t=80, b=40, l=40, r=40)
)

# Add three methyl groups to represent trimethylation
for methyl_y in [0.8, 0, -0.8]:
    fig.add_trace(go.Scatter(
        x=[3, 4.5],
        y=[0, methyl_y],
        mode="lines",
        line=dict(color="#8CCBB0", width=3),
        hoverinfo="skip"
    ))

fig.add_trace(go.Scatter(
    x=[4.5, 4.5, 4.5],
    y=[0.8, 0, -0.8],
    mode="markers+text",
    text=["CH₃", "CH₃", "CH₃"],
    textposition="middle center",
    textfont=dict(size=16, color="black"),
    marker=dict(
        size=48,
        color="#8CCBB0",
        opacity=1
    ),
    hovertext="Methyl group",
    hoverinfo="text"
))

# Label the lysine position
fig.add_annotation(
    x=3,
    y=-0.45,
    text="Position 27",
    showarrow=False,
    font=dict(size=16, color="white")
)


# Create the mutated histone visualisation
fig.add_trace(go.Scatter(
    x=[1, 3],
    y=[0, 0],
    mode="lines+markers+text",
    text=["H3", "M"],
    textposition="middle center",
    textfont=dict(size=20, color="black"),
    marker=dict(
        size=[85, 50],
        color=["#9675CE", "#F49A91"],
        opacity=1
    ),
    line=dict(color="#B69AFF", width=5),
    hovertext=[
        "Histone H3",
        "Methionine at position 27"
    ],
    hoverinfo="text",
    visible=False
))

# Add interactive comparison buttons
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.5,
            y=1.02,
            xanchor="center",
            yanchor="bottom",
            bgcolor="#E6DDF5",
            bordercolor="#B69AFF",
            borderwidth=3,
            font=dict(size=16, color="black"),
            active=0,
            showactive=True,
            buttons=[
                dict(
                    label="Normal chemical mark",
                    method="update",
                    args=[{
                        "visible": [
                            True, True, True,
                            True, True, False
                        ]
                    }]
                ),
                dict(
                    label="K27M mutation",
                    method="update",
                    args=[{
                        "visible": [
                            False, False, False,
                            False, False, True
                        ]
                    }]
                )
            ]
        )
    ],
    margin=dict(t=140, b=40, l=40, r=40)
)


# Add a beginner-friendly explanation
fig.add_annotation(
    x=0.5,
    y=0.06,
    xref="paper",
    yref="paper",
    text=(
        "<b>What am I looking at?</b><br>"
        "The green circles represent small chemical groups.<br>"
        "These can attach to lysine and help regulate<br>"
        "how cells use their genetic instructions."
    ),
    showarrow=False,
    align="center",
    bgcolor="#E6DDF5",
    bordercolor="#B69AFF",
    borderwidth=2,
    borderpad=12,
    font=dict(size=15, color="black")
)


# Change the explanation when a button is selected

normal_explanation = (
    "<b>What is happening?</b><br>"
    "Lysine can receive three small chemical groups.<br>"
    "This mark helps reduce the activity of certain genes.<br>"
    "Scientists call this H3K27 trimethylation."
)

mutation_explanation = (
    "<b>What has changed?</b><br>"
    "Methionine replaces lysine at position 27.<br>"
    "The same lysine methylation mark cannot form at this site.<br>"
    "H3 K27M can also reduce H3K27 trimethylation more widely.<br>"
    "This disrupts gene regulation and can contribute to DIPG."
)


# Set the initial explanation
fig.layout.annotations[1].text = normal_explanation

# Update the explanation with each button
fig.layout.updatemenus[0].buttons[0].args = [
    {"visible": [True, True, True, True, True, False]},
    {"annotations[1].text": normal_explanation}
]

fig.layout.updatemenus[0].buttons[1].args = [
    {"visible": [False, False, False, False, False, True]},
    {"annotations[1].text": mutation_explanation}
]

fig.layout.annotations[1].update(
    y=0.02,
    yanchor="bottom",
    font=dict(size=14, color="black")
)

fig.update_yaxes(range=[-3, 2])

fig.add_annotation(
    x=0.5,
    y=-0.08,
    xref="paper",
    yref="paper",
    text="Simplified educational diagram - not a molecular structure.",
    showarrow=False,
    font=dict(size=14, color="white")
)

fig.update_layout(margin=dict(b=100))

# Save the interactive methylation visualisation
fig.write_html("methylation_prototype.html")
fig.show(renderer="browser")
