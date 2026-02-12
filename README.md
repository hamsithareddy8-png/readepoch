# Project Documentation

## Folder Structure

```
./
  └── README.md
  └── readme_agent.py
  └── requirements.txt
src/
  └── main.py
```

## File Analysis

### .\.\README.md
- doc_sections: {'headings': ['# Project Documentation', '## Folder Structure', '## File Analysis', '### .\\.\\README.md', '### .\\.\\readme_agent.py', '### .\\.\\requirements.txt', '### .\\src\\main.py', '## Agent Design', '## Usage Instructions', '## Assumptions & Limitations']}

### .\.\readme_agent.py
- functions: ['def scan_folder(root_dir):', 'def analyze_python_file(path):', 'def analyze_requirements(path):', 'def analyze_markdown(path):', 'def analyze_files(structure, root_dir="."):', 'def format_tree(structure):', 'def generate_readme(structure, analysis):']
- classes: []
- imports: ['import os']

### .\.\requirements.txt
- dependencies: ['fastapi', 'uvicorn', 'python-dotenv']

### .\src\main.py
- functions: ['def home():', 'def greet(name: str):']
- classes: []
- imports: ['from fastapi import FastAPI']

## Agent Design
The README Generation Agent is built in Python. It:
1. Scans the project folder and builds a tree view.
2. Analyzes Python files (functions, classes, imports).
3. Reads requirements.txt for dependencies.
4. Reads Markdown files for headings.
5. Combines results into a single README.md file.

## Usage Instructions
1. Install dependencies: `pip install -r requirements.txt`
2. Run the agent: `python readme_agent.py`
3. A new README.md will be generated in the project root.

## Assumptions & Limitations
- Assumes files are inside `src/`.
- Analyzes only `.py`, `.md`, and `requirements.txt`.
- Ignores hidden/system folders.
- Provides structure, not deep code logic.
"# Reeadme" 
