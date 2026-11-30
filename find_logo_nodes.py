import json

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

def search_nodes(node, query):
    if query in node.get('name', '').lower():
        print(f"Found: [{node.get('id')}] '{node.get('name')}' ({node.get('type')})")
    for c in node.get('children', []):
        search_nodes(c, query)

search_nodes(data['document'], 'logo')
