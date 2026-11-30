import json

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

homepage = None
for page in data['document']['children']:
    for child in page['children']:
        if child['id'] == '1:39':
            homepage = child
            break

# Print detailed structure of each section
def summarize_section(node, depth=0):
    indent = '  ' * depth
    info = f"{indent}- [{node.get('id')}] {node.get('name')} ({node.get('type')})"
    if 'characters' in node:
        info += f" TEXT: '{node['characters']}'"
    for f in node.get('fills', []):
        if isinstance(f, dict) and f.get('type') == 'IMAGE':
            info += f" [IMG: {f.get('imageRef')}]"
    print(info)
    for c in node.get('children', []):
        summarize_section(c, depth + 1)

# Inspect sections
for c in homepage.get('children', []):
    print("=" * 60)
    print(f"SECTION: {c.get('name')} ({c.get('id')})")
    print("=" * 60)
    summarize_section(c)
