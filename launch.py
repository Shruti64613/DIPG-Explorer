
import subprocess
import sys
from pathlib import Path

project = Path(__file__).resolve().parent

while True:
    print("\n================================")
    print("      WELCOME TO DIPG EXPLORER")
    print("================================")
    print("Discover the science behind a childhood brain tumour.")
    print("No previous scientific knowledge needed!")
    print()

    print("1. Explore the human brain")
    print("2. Where does DIPG develop?")
    print("3. Inside our cells")
    print("4. One small change")
    print("5. Why does this change matter?")
    print("6. Our science word library")
    print("7. Exit")

    choice = input("\nChoose what you would like to explore: ")

    scripts = {
        "1": "main.py",
        "2": "mri_explorer.py",
        "3": "histone_explorer.py",
        "4": "mutation_explorer.py",
        "5": "methylation_explorer.py",
        "6": "glossary.py"
    }

    if choice in scripts:
        subprocess.run(
            [sys.executable, str(project / scripts[choice])],
            cwd=project
        )

    elif choice == "7":
        print("Thank you for exploring with us!")
        break

    else:
        print("Please choose a number between 1 and 7.")
