import os
from scanner import scan_project
from readme_generator import generate_readme

PROJECT_PATH = "."  # current folder
OUTPUT_FILE = "README.md"

def main():
    print("Scanning project...")
    metadata = scan_project(PROJECT_PATH)

    print("Generating README using Gemini...")
    readme = generate_readme(metadata)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(readme)

    print(f"README.md generated at: {os.path.abspath(OUTPUT_FILE)}")


if __name__ == "__main__":
    main()
