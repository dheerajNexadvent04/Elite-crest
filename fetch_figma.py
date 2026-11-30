import os
import json
import urllib.request

FILE_KEY = "9QYJY0QCPwxC94goF6MrW8"
TOKEN = os.environ["FIGMA_TOKEN"]  # set FIGMA_TOKEN in your environment

def api_get(endpoint):
    url = f"https://api.figma.com/v1/{endpoint}"
    req = urllib.request.Request(url, headers={"X-Figma-Token": TOKEN})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode('utf-8'))

print("Fetching file data...")
data = api_get(f"files/{FILE_KEY}")
print(f"File Name: {data.get('name')}")
print(f"Last Modified: {data.get('lastModified')}")

# Save JSON structure
with open("figma_file.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print("Saved figma_file.json")

# Find nodes of interest
document = data.get("document", {})
pages = document.get("children", [])
for page in pages:
    print(f"Page: {page.get('name')} (id: {page.get('id')})")
    for child in page.get("children", []):
        print(f"  Frame: {child.get('name')} (id: {child.get('id')}, type: {child.get('type')})")
