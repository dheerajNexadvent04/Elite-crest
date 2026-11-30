import json
from collections import Counter

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

fonts = Counter()
colors = Counter()

def extract_styles(node):
    if 'style' in node:
        s = node['style']
        font_name = f"{s.get('fontFamily')} ({s.get('fontWeight')}, {s.get('fontSize')}px)"
        fonts[font_name] += 1
    for f in node.get('fills', []):
        if isinstance(f, dict) and f.get('type') == 'SOLID' and 'color' in f:
            c = f['color']
            r, g, b = int(c.get('r', 0)*255), int(c.get('g', 0)*255), int(c.get('b', 0)*255)
            a = f.get('opacity', 1)
            hex_color = f"#{r:02x}{g:02x}{b:02x}"
            colors[hex_color] += 1
    for child in node.get('children', []):
        extract_styles(child)

extract_styles(data['document'])

print("Top Fonts used:")
for f, count in fonts.most_common(15):
    print(f"  {f}: {count}")

print("\nTop Colors used:")
for c, count in colors.most_common(15):
    print(f"  {c}: {count}")
