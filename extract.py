import json
import re

with open(r'c:\Users\LENOVO\.gemini\antigravity\brain\60306721-6292-4784-91fa-2f337cf09f16\.system_generated\logs\overview.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Look for blocks starting with 'File Path: `file:///c:/projects/edtech-guard/frontend/src/pages/ChatPage.jsx`'
blocks = re.findall(r'File Path: `file:///c:/projects/edtech-guard/frontend/src/pages/ChatPage\.jsx`.*?Showing lines \d+ to \d+\nThe following code has been modified.*?\n(.*?)(?=\n(?:The above content|\\n|")|$)', content, re.DOTALL)

for i, block in enumerate(blocks):
    print(f"Found block {i}, length: {len(block)}")
    with open(f"extracted_{i}.txt", "w", encoding="utf-8") as out:
        clean_block = re.sub(r'^\d+:\s?', '', block, flags=re.MULTILINE)
        out.write(clean_block)
