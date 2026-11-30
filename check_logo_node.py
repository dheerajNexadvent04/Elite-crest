import json

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

def find_node(node, nid):
    if node.get('id') == nid:
        return node
    for c in node.get('children', []):
        res = find_node(c, nid)
        if res: return res
    return None

header_logo = find_node(data['document'], '1:41')
print(json.dumps(header_logo, indent=2))
