import os

# Step 2: Scan the folder
def scan_folder(root_dir):
    structure = {}
    for dirpath, _, filenames in os.walk(root_dir):
        # Skip noise folders
        if any(skip in dirpath for skip in ["__pycache__", ".git", ".env", "venv"]):
            continue

        rel_path = os.path.relpath(dirpath, root_dir)
        clean_files = [f for f in filenames if not f.startswith('.')]
        structure[rel_path] = clean_files
    return structure

# Step 3: File analyzers
def analyze_python_file(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    functions = [line.strip() for line in lines if line.strip().startswith("def ")]
    classes = [line.strip() for line in lines if line.strip().startswith("class ")]
    imports = [line.strip() for line in lines if line.strip().startswith("import ") or line.strip().startswith("from ")]
    return {"functions": functions, "classes": classes, "imports": imports}

def analyze_requirements(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def analyze_markdown(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    headings = [line.strip() for line in lines if line.strip().startswith("#")]
    return {"headings": headings}

def analyze_files(structure, root_dir="."):
    analysis = {}
    for folder, files in structure.items():
        for f in files:
            path = os.path.join(root_dir, folder, f)
            if f.endswith(".py"):
                analysis[path] = analyze_python_file(path)
            elif f == "requirements.txt":
                analysis[path] = {"dependencies": analyze_requirements(path)}
            elif f.endswith(".md"):
                analysis[path] = {"doc_sections": analyze_markdown(path)}
            else:
                analysis[path] = {"info": "No special analysis"}
    return analysis

# Step 4: Format into a tree view
def format_tree(structure):
    tree = "## Folder Structure\n\n```\n"
    for folder, files in structure.items():
        tree += f"{folder}/\n"
        for f in files:
            tree += f"  └── {f}\n"
    tree += "```\n"
    return tree

def generate_readme(structure, analysis):
    readme = "# Project Documentation\n\n"
    readme += format_tree(structure) + "\n"
    readme += "## File Analysis\n\n"
    for path, details in analysis.items():
        readme += f"### {path}\n"
        for key, value in details.items():
            readme += f"- {key}: {value}\n"
        readme += "\n"

    # Extra sections
    readme += "## Agent Design\n"
    readme += "The README Generation Agent is built in Python. It:\n"
    readme += "1. Scans the project folder and builds a tree view.\n"
    readme += "2. Analyzes Python files (functions, classes, imports).\n"
    readme += "3. Reads requirements.txt for dependencies.\n"
    readme += "4. Reads Markdown files for headings.\n"
    readme += "5. Combines results into a single README.md file.\n\n"

    readme += "## Usage Instructions\n"
    readme += "1. Install dependencies: `pip install -r requirements.txt`\n"
    readme += "2. Run the agent: `python readme_agent.py`\n"
    readme += "3. A new README.md will be generated in the project root.\n\n"

    readme += "## Assumptions & Limitations\n"
    readme += "- Assumes files are inside `src/`.\n"
    readme += "- Analyzes only `.py`, `.md`, and `requirements.txt`.\n"
    readme += "- Ignores hidden/system folders.\n"
    readme += "- Provides structure, not deep code logic.\n"

    return readme

if __name__ == "__main__":
    project_structure = scan_folder(".")
    file_analysis = analyze_files(project_structure)

    readme_content = generate_readme(project_structure, file_analysis)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("README.md has been generated successfully!")