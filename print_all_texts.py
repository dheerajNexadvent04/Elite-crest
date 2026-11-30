import json

with open('sections_parsed.json', 'r', encoding='utf-8') as f:
    sections = json.load(f)

def print_texts(node, prefix=""):
    if 'text' in node:
        print(f"{prefix} \"{node['text']}\"")
    for c in node.get('children', []):
        print_texts(c, prefix + "  ")

for sec in sections:
    print("=" * 60)
    print("SECTION:", sec.get('name'))
    print("=" * 60)
    print_texts(sec)
