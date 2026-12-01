import os
import ast
import json
import re

def analyze_python_files(start_path):
    functions = []
    tests = []
    test_coverage = set()
    total_funcs = 0
    
    for root, dirs, files in os.walk(start_path):
        if 'node_modules' in root or '.venv' in root or '__pycache__' in root:
            continue
            
        for file in files:
            if file.endswith('.py'):
                filepath = os.path.join(root, file)
                rel_path = os.path.relpath(filepath, start_path)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        tree = ast.parse(f.read())
                    
                    is_test_file = file.startswith('test_')
                    
                    for node in ast.walk(tree):
                        if isinstance(node, ast.FunctionDef) or isinstance(node, ast.AsyncFunctionDef):
                            func_name = node.name
                            purpose = ast.get_docstring(node)
                            if purpose:
                                purpose = purpose.split('\n')[0][:100]
                            else:
                                purpose = "No docstring provided"
                                
                            returns = "Unknown"
                            if node.returns:
                                if isinstance(node.returns, ast.Name):
                                    returns = node.returns.id
                                elif isinstance(node.returns, ast.Constant):
                                    returns = str(node.returns.value)
                            
                            if is_test_file and func_name.startswith('test_'):
                                tests.append({
                                    "test_name": func_name,
                                    "file": rel_path,
                                    "purpose": purpose
                                })
                            else:
                                total_funcs += 1
                                functions.append({
                                    "name": func_name,
                                    "file": rel_path,
                                    "purpose": purpose,
                                    "returns": returns
                                })
                except Exception as e:
                    print(f"Error parsing {filepath}: {e}")
                    
    return functions, tests, total_funcs

def analyze_js_files(start_path):
    functions = []
    pages = []
    total_funcs = 0
    
    page_regex = re.compile(r'function\s+([A-Z]\w+)|const\s+([A-Z]\w+)\s*=\s*(?:=>|\([^)]*\)\s*=>)')
    css_import_regex = re.compile(r'import\s+.*\.css.*')
    
    for root, dirs, files in os.walk(start_path):
        if 'node_modules' in root or 'dist' in root:
            continue
            
        for file in files:
            if file.endswith('.js') or file.endswith('.jsx'):
                filepath = os.path.join(root, file)
                rel_path = os.path.relpath(filepath, start_path)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    css_imports = css_import_regex.findall(content)
                    
                    if 'pages' in root.split(os.sep) or 'components' in root.split(os.sep):
                        matches = page_regex.findall(content)
                        for match in matches:
                            comp_name = match[0] or match[1]
                            pages.append({
                                "name": comp_name,
                                "file": rel_path,
                                "css": ", ".join(css_imports) if css_imports else "Tailwind/Inline/Unknown"
                            })
                            
                    # Simplistic function counting for JS
                    func_count = len(re.findall(r'function\s+\w+|=>', content))
                    total_funcs += func_count
                    if func_count > 0:
                         functions.append({
                             "file": rel_path,
                             "count": func_count
                         })
                         
                except Exception as e:
                    pass
                    
    return functions, pages, total_funcs

backend_funcs, backend_tests, be_count = analyze_python_files('c:/projects/edtech-guard/backend')
frontend_funcs, frontend_pages, fe_count = analyze_js_files('c:/projects/edtech-guard/frontend/src')

output = {
    "backend": {
        "total_functions": be_count,
        "functions": backend_funcs,
        "tests": backend_tests
    },
    "frontend": {
        "total_functions": fe_count,
        "pages": frontend_pages
    }
}

with open('c:/projects/edtech-guard/audit_results.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, indent=2)
print("Audit complete.")
