import json

with open('figma_file.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for page in data['document']['children']:
    for child in page['children']:
        if child['id'] == '1:39':
            for sec in child['children']:
                if 'Philosophy' in sec.get('name', ''):
                    print(json.dumps(sec, indent=2))
