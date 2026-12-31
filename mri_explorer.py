# DIPG Explorer
# Investigating structural MRI data

import gzip
import struct
from pathlib import Path
from importlib.util import find_spec

# Locate the MRI dataset within the installed Nilearn package
nilearn_spec = find_spec("nilearn")

if nilearn_spec is None or nilearn_spec.origin is None:
    raise ImportError("Please install Nilearn using requirements.txt.")

mri_path = (
    Path(nilearn_spec.origin).parent
    / "datasets" / "data"
    / "mni_icbm152_t1_tal_nlin_sym_09a_converted.nii.gz"
)


print("MRI dataset located:")
print(mri_path.name)

# Read the NIfTI header
with gzip.open(mri_path, "rb") as file:
    header = file.read(348)

# Identify byte order
endian = "<"

if struct.unpack_from("<i", header, 0)[0] != 348:
    endian = ">"

if struct.unpack_from(endian + "i", header, 0)[0] != 348:
    raise ValueError("Expected a NIfTI-1 header")

# Extract image dimensions
dimensions = struct.unpack_from(
    endian + "8h", header, 40
)

print("MRI dimensions:", dimensions[1:4])
print("MRI header loaded successfully!")
voxel_spacing = struct.unpack_from(endian + "8f", header, 76)
qform_code = struct.unpack_from(endian + "h", header, 252)[0]
sform_code = struct.unpack_from(endian + "h", header, 254)[0]

print("Voxel spacing:", voxel_spacing[1:4])
print("Qform code:", qform_code)
print("Sform code:", sform_code)

for offset_row in (280, 296, 312):
    print("Affine row:", struct.unpack_from(
        endian + "4f", header, offset_row
    ))
# Import our visualisation library
import plotly.graph_objects as go

# Read MRI storage information
datatype = struct.unpack_from(endian + "h", header, 70)[0]
offset = int(struct.unpack_from(endian + "f", header, 108)[0])

scl_slope = struct.unpack_from(endian + "f", header, 112)[0]
scl_inter = struct.unpack_from(endian + "f", header, 116)[0]

print("Intensity scaling slope:", scl_slope)
print("Intensity scaling intercept:", scl_inter)

nx, ny, nz = dimensions[1:4]

formats = {
    2: "B",
    4: "h",
    8: "i",
    16: "f",
    64: "d",
    256: "b",
    512: "H",
    768: "I"
}

fmt = endian + formats[datatype]
size = struct.calcsize(fmt)

# Read the MRI voxel data
with gzip.open(mri_path, "rb") as file:
    file.seek(offset)
    raw = file.read(nx * ny * nz * size)

# Extract the central sagittal slice
middle = nx // 2

image = []

for z in range(nz):
    row = []

    for y in range(ny):
        index = middle + nx * (y + ny * z)
        value = struct.unpack_from(fmt, raw, index * size)[0]
        row.append(value)

    image.append(row)

# Display the MRI
fig = go.Figure(go.Heatmap(
    z=image,
    x=[y - 134 for y in range(ny)],
    y=[z - 72 for z in range(nz)],
    colorscale="Gray",
    showscale=False,
    hovertemplate=(
        "Anterior/posterior: %{x}<br>"
        "Superior/inferior: %{y}<br>"
        "MRI intensity: %{z}"
        "<extra></extra>"
    )
))
fig.add_trace(go.Scatter(
    
    x=[-25],
    y=[-43],
    mode="markers+text",
    text=["Pons"],
    textposition="middle right",
    textfont=dict(size=16, color="white"),
    marker=dict(
        size=16,
        color="mediumpurple",
        line=dict(color="white", width=2)
    ),
    name="Pons",
    hovertemplate=(
        "<b>Pons</b><br><br>"
        "A region of the brainstem involved in<br>"
        "breathing and facial movement.<br><br>"
        "<b>What is DIPG?</b><br>"
        "Diffuse Intrinsic Pontine Glioma is an<br>"
        "aggressive brain tumour that primarily<br>"
        "affects children and develops in the pons.<br><br>"
        "Tumour cells infiltrate surrounding tissue,<br>"
        "making surgical removal particularly difficult.<br><br>"
        "Approximate educational marker.<br>"
        "No tumour is shown."
        "<extra></extra>"
    )
))

fig.update_layout(
    title="DIPG Explorer - Sagittal MRI",
    paper_bgcolor="#151520",
    plot_bgcolor="#151520",
    font=dict(color="white"),
    xaxis=dict(visible=False),
    yaxis=dict(
        visible=False,
        scaleanchor="x",
        scaleratio=1
    ),
    margin=dict(b=110),
    annotations=[
        dict(
            text=(
                "Reference brain MRI - no tumour is shown.<br>"
                "The purple marker indicates the approximate location of the pons."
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


fig.write_html("mri_prototype.html")
fig.show(renderer="browser")