
# DIPG Explorer - Our Science Word Library
# Scientific words explained in everyday language

glossary = {
    "Amino acid":
        "A small building block used to make proteins.",

    "Brainstem":
        "The part of the brain that connects to the spinal cord.",

    "Cell":
        "A tiny living unit that makes up our bodies.",

    "DNA":
        "A molecule that stores the instructions our bodies need to grow and work.",

    
"DIPG":
    "Diffuse Intrinsic Pontine Glioma. An aggressive brain tumour that develops in the pons and mainly affects children.",

    

    "Gee":
        "A section of DNA containing instructions used by our cells.",

    "Gene regulation":
        "How cells control when and how much they use their genetic instructions.",

    "Histone":
        "A protein that helps organise and package DNA inside a cell.",

    "Histone H3":
        "One type of protein that helps package DNA.",

    "H3 K27M":
        "A change in histone H3 where a building block called lysine is replaced by methionine at position 27.",

    "Lysine (K)":
        "One of the building blocks used to make proteins.",

    "Methionine (M)":
        "Another building block used to make proteins.",

    "Methyl group (CH3)":
        "A small chemical group that can attach to molecules such as proteins or DNA.",

    "Methylation":
        "The process of adding small chemical groups called methyl groups to a molecule.",

    "Trimethylation":
        "When three methyl groups are added to a particular site.",

    "H3K27me3":
        "A chemical mark made of three methyl groups attached to lysine at position 27 of histone H3.",

    "Mutation":
        "A change in the genetic instructions stored in DNA.",

    "MRI":
        "A type of scan that uses magnets and radio waves to create pictures of the inside of the body.",

    "Pons":
        "A part of the brainstem that helps with breathing, sleep and movement.",

    "Protein":
        "A molecule that carries out important jobs inside our bodies.",

    "Tumour":
        "An abnormal growth of cells. Not all tumours are cancerous.",

    "Epigenetics":
        "How cells control the use of their genetic instructions without changing the DNA sequence."
}

# Create the interactive science word library

import webbrowser
from pathlib import Path
from html import escape

# Organise the words alphabetically
word_cards = ""

for word, definition in sorted(glossary.items()):
    word_cards += f"""
    <article class="word-card">
        <h2>{escape(word)}</h2>
        <p>{escape(definition)}</p>
    </article>
    """

# Create the browser interface
html_start = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DIPG Explorer - Science Word Library</title>

<style>
    body {
        background: #151520;
        color: white;
        font-family: Arial, sans-serif;
        margin: 0;
        padding: 20px;
    }

    main {
        max-width: 750px;
        margin: auto;
    }

    h1 {
        color: #B69AFF;
        text-align: center;
        font-size: 26px;
    }

    .intro {
        text-align: center;
        line-height: 1.5;
    }

    label {
        display: block;
        margin-bottom: 8px;
    }

    input {
        width: 100%;
        padding: 14px;
        font-size: 17px;
        border-radius: 20px;
        border: 2px solid #B69AFF;
        box-sizing: border-box;
    }

    .word-card {
        background: #E6DDF5;
        color: #151520;
        padding: 15px;
        border-radius: 18px;
        margin-bottom: 12px;
    }

    .word-card h2 {
        font-size: 18px;
        margin: 0 0 8px;
    }

    .word-card p {
        font-size: 16px;
        line-height: 1.5;
        margin: 0;
    }

    .library {
        max-height: 60vh;
        overflow-y: auto;
        padding-right: 8px;
    }
</style>
</head>

<body>
<main>

<h1>Our Science Word Library</h1>

<p class="intro">
    Science explained in everyday language.
    No previous scientific knowledge needed!
</p>

<label for="search">Find a scientific word:</label>

<input type="search" id="search"
       placeholder="Try DNA, protein or mutation..."
       oninput="searchWords()">

<p id="resultCount" aria-live="polite"></p>

<div class="library">
"""

html_end = """
</div>
</main>

<script>
function searchWords() {
    const search = document.getElementById("search")
        .value.toLowerCase().trim();

    const cards = document.querySelectorAll(".word-card");
    let count = 0;

    cards.forEach(card => {
        const match = card.textContent
            .toLowerCase().includes(search);

        card.hidden = !match;

        if (match) {
            count++;
        }
    });

    document.getElementById("resultCount").textContent =
        count === 0
        ? "No matching words. Try another search."
        : count + " words found";
}

searchWords();
</script>

</body>
</html>
"""

# Save and open our interactive library
if __name__ == "__main__":
    output = Path(__file__).resolve().parent / "glossary.html"

    output.write_text(
        html_start + word_cards + html_end,
        encoding="utf-8"
    )

    webbrowser.open(output.as_uri())
