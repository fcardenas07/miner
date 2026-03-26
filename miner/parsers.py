import ast
import re


def extract_python_functions(file_path):
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            tree = ast.parse(f.read())
    except Exception:
        return []

    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            names.append(node.name)

    return names


METHOD_PATTERN = re.compile(r"\b(?:public|private|protected)?\s+\w+\s+(\w+)\s*\(")


def extract_java_methods(file_path):
    names = []

    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                match = METHOD_PATTERN.search(line)
                if match:
                    names.append(match.group(1))
    except Exception:
        return []

    return names


def extract_names(file_path):
    if file_path.endswith(".py"):
        return extract_python_functions(file_path)
    elif file_path.endswith(".java"):
        return extract_java_methods(file_path)
    return []
