import os
import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all src="./assets/..." or href="./assets/..."
matches = re.findall(r'(?:src|href)=["\'](\./assets/[^"\']+)["\']', content)

print(f"Checking {len(matches)} asset references in index.html:")
all_exist = True
for m in set(matches):
    clean_path = m.replace('./', '')
    exists = os.path.exists(clean_path)
    status = "OK" if exists else "MISSING"
    print(f"  [{status}] {clean_path}")
    if not exists:
        all_exist = False

if all_exist:
    print("\nALL ASSETS EXIST!")
else:
    print("\nSOME ASSETS MISSING!")
