import json

with open('c:/projects/edtech-guard/audit_results.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

backend = data['backend']
frontend = data['frontend']

markdown = "# 1. Function Inventory\n\n"
markdown += f"**Total Functions (Backend):** {backend['total_functions']}\n"
markdown += f"**Total Functions (Frontend components/handlers):** {frontend['total_functions']}\n\n"

# Group backend functions by file
grouped_funcs = {}
for func in backend['functions']:
    file = func['file']
    if file not in grouped_funcs:
        grouped_funcs[file] = []
    grouped_funcs[file].append(func)

for file, funcs in grouped_funcs.items():
    markdown += f"### Module: {file}\n"
    for func in funcs:
        markdown += f"- **`{func['name']}`**: {func['purpose']} *(Returns: {func['returns']})*\n"
    markdown += "\n"

markdown += "# 3. Pages & Frontend Structure\n\n"
markdown += "| Page Name | File Path | CSS Used | Purpose |\n"
markdown += "|---|---|---|---|\n"
for page in frontend['pages']:
    name = page['name']
    file = page['file']
    css = page['css']
    markdown += f"| {name} | {file} | {css} | Main component definition |\n"

markdown += "\n# 4. Test Case Inventory\n\n"
for test in backend['tests']:
    markdown += f"- **`{test['test_name']}`** (in `{test['file']}`): {test['purpose']}\n"

with open('c:/projects/edtech-guard/report_data.md', 'w', encoding='utf-8') as f:
    f.write(markdown)
