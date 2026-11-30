import json

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

homepage = None
for page in data['document']['children']:
    for child in page['children']:
        if child['id'] == '1:39':
            homepage = child
            break

print(f"HomePage width: {homepage.get('absoluteBoundingBox', {}).get('width')}, height: {homepage.get('absoluteBoundingBox', {}).get('height')}")
print("\nDirect sections:")
for c in homepage.get('children', []):
    bb = c.get('absoluteBoundingBox', {})
    print(f"- [{c.get('id')}] {c.get('name')} ({c.get('type')}) y={bb.get('y')} h={bb.get('height')}")

# Collect all image fills and SVG components
image_refs = set()
nodes_to_export = []

def find_assets(node):
    for f in node.get('fills', []):
        if isinstance(f, dict) and f.get('type') == 'IMAGE':
            image_refs.add(f.get('imageRef'))
    # Also find vectors / components that would be good to export as SVG
    if node.get('type') in ['VECTOR', 'BOOLEAN_OPERATION', 'COMPONENT', 'INSTANCE', 'GROUP']:
        # If it's a logo or icon
        name_lower = node.get('name', '').lower()
        if any(k in name_lower for k in ['logo', 'icon', 'vector', 'svg', 'arrow', 'social', 'brand']):
            nodes_to_export.append((node.get('id'), node.get('name')))
    for c in node.get('children', []):
        find_assets(c)

find_assets(homepage)
print(f"\nFound {len(image_refs)} unique image refs.")
print(f"Potential export nodes: {len(nodes_to_export)}")
for nid, nname in nodes_to_export[:15]:
    print(f"  {nid}: {nname}")
