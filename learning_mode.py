# DIPG Explorer - Accessible Learning Library
# No prior medical knowledge required

explanations = {
    "pons": {
        "beginner": (
            "The pons is a small part of the brain "
            "that helps control breathing, facial "
            "movements and communication within the brain."
        ),
        "scientific": (
            "The pons is a region of the brainstem "
            "involved in respiratory regulation, "
            "cranial nerve functions and neural signalling."
        )
    },

    "dna": {
        "beginner": (
            "DNA is like an instruction book that "
            "contains information our cells need "
            "to grow and function."
        ),
        "scientific": (
            "DNA is a nucleic acid that stores "
            "genetic information in its nucleotide sequence."
        )
    },

    "histones": {
        "beginner": (
            "Histones are proteins that act like "
            "tiny spools around which DNA wraps."
        ),
        "scientific": (
            "Histones package DNA into nucleosomes "
            "and participate in regulating gene expression."
        )
    },

    "k27m": {
        "beginner": (
            "One building block of a protein is "
            "replaced by another. This can disturb "
            "how cells use their genetic instructions."
        ),
        "scientific": (
            "H3 K27M is a lysine-to-methionine "
            "substitution at histone H3 residue 27 "
            "that disrupts normal H3K27 methylation."
        )
    }
}


def get_explanation(topic, mode="beginner"):
    return explanations[topic][mode]


if __name__ == "__main__":
    print("BEGINNER MODE:")
    print(get_explanation("k27m", "beginner"))

    print("\nSCIENTIFIC MODE:")
    print(get_explanation("k27m", "scientific"))