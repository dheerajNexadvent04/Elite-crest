import json

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

homepage = None
for page in data['document']['children']:
    for child in page['children']:
        if child['id'] == '1:39':
            homepage = child
            break

def dump_node(node):
    res = {}
    if 'name' in node: res['name'] = node['name']
    if 'type' in node: res['type'] = node['type']
    if 'characters' in node: res['text'] = node['characters']
    if 'fills' in node:
        fills = []
        for f in node['fills']:
            if isinstance(f, dict):
                if f.get('type') == 'IMAGE':
                    fills.append({'type': 'IMAGE', 'ref': f.get('imageRef')})
        if fills: res['fills'] = fills
    if 'children' in node:
        res['children'] = [dump_node(c) for c in node['children']]
    return res

sections_data = [dump_node(c) for c in homepage.get('children', [])]
with open('sections_parsed.json', 'w', encoding='utf-8') as f:
    json.dump(sections_data, f, indent=2)

print("Saved sections_parsed.json")
