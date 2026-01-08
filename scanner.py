import os
import ast

def build_tree(path, prefix=""):
    tree_lines = []
    entries = sorted(os.listdir(path))

    for i, entry in enumerate(entries):
        full = os.path.join(path, entry)
        connector = "└── " if i == len(entries) - 1 else "├── "

        tree_lines.append(prefix + connector + entry)

        if os.path.isdir(full) and not entry.startswith("."):
            extension = "    " if i == len(entries) - 1 else "│   "
            tree_lines.extend(build_tree(full, prefix + extension))

    return tree_lines


def extract_python_metadata(file_path):
    functions = []
    classes = []
    top_level_code = []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            node = ast.parse(content)

            for n in ast.walk(node):
                if isinstance(n, ast.FunctionDef):
                    functions.append(n.name)
                if isinstance(n, ast.ClassDef):
                    classes.append(n.name)


        top_lines = content.splitlines()[:15]
        top_level_code = [line for line in top_lines if line.strip()]

    except Exception:
        pass

    return functions, classes, top_level_code


def detect_framework(content):
    if "FastAPI()" in content or "from fastapi" in content.lower():
        return "FastAPI"
    if "Flask(" in content or "from flask" in content.lower():
        return "Flask"
    if "django" in content.lower() or "urlpatterns" in content.lower():
        return "Django"
    return None


def scan_project(root):
    metadata = {
        "project_name": os.path.basename(os.path.abspath(root)),
        "files": [],
        "tree": [],
        "functions": {},
        "classes": {},
        "dependencies": [],
        "framework": None,
        "sample_snippets": [],
    }


    metadata["tree"] = build_tree(root)


    for dirpath, _, filenames in os.walk(root):
        for file in filenames:
            if file.startswith("."):
                continue

            full_path = os.path.join(dirpath, file)
            rel_path = os.path.relpath(full_path, root)

            metadata["files"].append(rel_path)


            if file.endswith(".py"):
                funcs, classes, snippet = extract_python_metadata(full_path)
                metadata["functions"][rel_path] = funcs
                metadata["classes"][rel_path] = classes
                metadata["sample_snippets"].extend(snippet)

                with open(full_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    fw = detect_framework(content)
                    if fw:
                        metadata["framework"] = fw


    req_path = os.path.join(root, "requirements.txt")
    if os.path.exists(req_path):
        with open(req_path, "r") as f:
            metadata["dependencies"] = [line.strip() for line in f if line.strip()]

    return metadata
