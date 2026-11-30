import json
import os
import shutil

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

homepage = None
for page in data['document']['children']:
    for child in page['children']:
        if child['id'] == '1:39':
            homepage = child
            break

image_map = {}

def walk_find_images(node, section_name=""):
    cur_sec = section_name
    if node.get('type') == 'FRAME' and not section_name:
        cur_sec = node.get('name')
    
    for f in node.get('fills', []):
        if isinstance(f, dict) and f.get('type') == 'IMAGE':
            ref = f.get('imageRef')
            bb = node.get('absoluteBoundingBox', {})
            image_map[ref] = {
                'node_id': node.get('id'),
                'node_name': node.get('name'),
                'section': cur_sec,
                'width': bb.get('width'),
                'height': bb.get('height')
            }
            print(f"Ref: {ref} -> {cur_sec} / '{node.get('name')}' ({bb.get('width')}x{bb.get('height')})")
    for c in node.get('children', []):
        walk_find_images(c, cur_sec)

for c in homepage.get('children', []):
    walk_find_images(c, c.get('name'))

print("\n--- Summary Mapping ---")
for ref, info in image_map.items():
    print(f"{ref}: {info['section']} -> {info['node_name']} ({info['width']}x{info['height']})")
