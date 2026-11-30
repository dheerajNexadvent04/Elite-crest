import json

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for page in data['document']['children']:
    for child in page['children']:
        if child['id'] == '1:39':
            for sec in child['children']:
                if 'Philosophy' in sec.get('name', ''):
                    def show(n, d=0):
                        print("  "*d + f"{n.get('name')} ({n.get('type')}) {repr(n.get('characters', ''))}")
                        for c in n.get('children', []):
                            show(c, d+1)
                    show(sec)
