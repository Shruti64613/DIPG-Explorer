# DIPG Explorer - Interactive Brain Anatomy

import gzip
import base64
import zlib
import struct
import xml.etree.ElementTree as ET
from pathlib import Path
from importlib.util import find_spec
import plotly.graph_objects as go


# Read anatomical surface data
def load_brain_surface(filename):

    with gzip.open(filename, "rb") as file:
        root = ET.fromstring(file.read())

    geometry = {}

    for item in root.findall("DataArray"):

        intent = item.attrib["Intent"]
        encoding = item.attrib["Encoding"]
        datatype = item.attrib["DataType"]

        text = item.find("Data").text

        if encoding == "ASCII":
            converter = float if "FLOAT" in datatype else int
            values = [converter(v) for v in text.split()]

        else:
            raw = base64.b64decode(text)

            if encoding == "GZipBase64Binary":
                raw = zlib.decompress(raw, wbits=47)

            formats = {
                "NIFTI_TYPE_FLOAT32": "f",
                "NIFTI_TYPE_INT32": "i"
            }

            endian = "<" if item.attrib["Endian"] == "LittleEndian" else ">"

            values = [
                value[0]
                for value in struct.iter_unpack(
                    endian + formats[datatype], raw
                )
            ]

        if item.attrib.get("ArrayIndexingOrder") == "ColumnMajorOrder":
            n = len(values) // 3
            geometry[intent] = list(zip(
                values[:n], values[n:2*n], values[2*n:]
            ))
        else:
            geometry[intent] = [
                values[i:i+3]
                for i in range(0, len(values), 3)
            ]

    return (
        geometry["NIFTI_INTENT_POINTSET"],
        geometry["NIFTI_INTENT_TRIANGLE"]
    )


# Create our interactive brain
fig = go.Figure()


# Locate anatomical data within the installed Nilearn package
nilearn_spec = find_spec("nilearn")

if nilearn_spec is None or nilearn_spec.origin is None:
    raise ImportError("Please install Nilearn using requirements.txt.")

data_directory = (
    Path(nilearn_spec.origin).parent
    / "datasets" / "data" / "fsaverage5"
)


for hemisphere in ["left", "right"]:

    filename = f"pial_{hemisphere}.gii.gz"

    path = data_directory / filename

    print(f"Loading {hemisphere} hemisphere...")

    coordinates, faces = load_brain_surface(path)

    x, y, z = zip(*coordinates)
    i, j, k = zip(*faces)

    fig.add_trace(go.Mesh3d(
        x=list(x),
        y=list(y),
        z=list(z),
        i=list(i),
        j=list(j),
        k=list(k),
        color="lavender",
        name=f"{hemisphere.title()} hemisphere",
        hovertemplate=(
    f"<b>{hemisphere.title()} cerebral hemisphere</b><br>"
    "Involved in thinking, memory, sensation<br>"
    "and voluntary movement."
    "<extra></extra>"
),
lighting=dict(
    ambient=0.5,
    diffuse=0.8,
    specular=0.2,
    roughness=0.6
),
        showlegend=True
    ))


# Visual appearance

fig.update_layout(
    title="DIPG Explorer - Human Brain Anatomy",
    paper_bgcolor="#151520",
    font=dict(color="white"),
    scene=dict(
        aspectmode="data",
        camera=dict(
            eye=dict(x=0.9, y=0.9, z=0.5)
        ),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        bgcolor="#151520"
    ),
    margin=dict(b=100),
    annotations=[
        dict(
            text=(
                "Reference model of the cerebral cortex.<br>"
                "The brainstem, pons and cerebellum are not shown."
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


print("Displaying brain anatomy...")
fig.write_html("brain_prototype.html")
fig.show(renderer="browser")
