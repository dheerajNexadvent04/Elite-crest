import os
import json
import urllib.request

FILE_KEY = "9QYJY0QCPwxC94goF6MrW8"
TOKEN = os.environ["FIGMA_TOKEN"]  # set FIGMA_TOKEN in your environment

os.makedirs("public/assets/images", exist_ok=True)
os.makedirs("public/assets/svgs", exist_ok=True)

def api_get(endpoint):
    url = f"https://api.figma.com/v1/{endpoint}"
    req = urllib.request.Request(url, headers={"X-Figma-Token": TOKEN})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode('utf-8'))

print("1. Fetching image fill URLs...")
img_meta = api_get(f"files/{FILE_KEY}/images")
meta_images = img_meta.get("meta", {}).get("images", {})
print(f"Found {len(meta_images)} image fills.")

for ref, img_url in meta_images.items():
    if not img_url:
        continue
    filepath = f"public/assets/images/{ref}.png"
    print(f"Downloading image {ref} -> {filepath}...")
    try:
        urllib.request.urlretrieve(img_url, filepath)
    except Exception as e:
        print(f"Failed {ref}: {e}")

# Also let's render key vector frames or icons as SVG:
# E.g. Logo, social icons, arrow icons, semicircles, etc.
nodes_to_render = [
    ("1:41", "logo-header"), # Logo in Header
    ("1:250", "logo-footer"), # Logo in Footer
    ("1:167", "philosophy-arch"), # Arch shape / diagram
    ("1:231", "footer-bg-vector"),
    ("1:325", "soundwave-mail-1"),
    ("1:326", "soundwave-mail-2"),
    ("1:337", "icon-instagram"),
    ("1:338", "icon-youtube"),
    ("1:339", "icon-facebook"),
    ("1:340", "icon-linkedin"),
    ("1:253", "footer-yt"),
    ("1:256", "footer-insta"),
    ("1:260", "footer-fb"),
    ("1:49", "hero-youtube-btn-icon"),
]

# We can query node images in batch
node_ids = ",".join([nid for nid, _ in nodes_to_render])
print(f"2. Rendering {len(nodes_to_render)} vector nodes as SVG...")
svg_res = api_get(f"images/{FILE_KEY}?ids={node_ids}&format=svg")
images_map = svg_res.get("images", {})

for nid, name in nodes_to_render:
    svg_url = images_map.get(nid)
    if svg_url:
        filepath = f"public/assets/svgs/{name}.svg"
        print(f"Downloading SVG {name} ({nid}) -> {filepath}...")
        try:
            urllib.request.urlretrieve(svg_url, filepath)
        except Exception as e:
            print(f"Failed SVG {name}: {e}")

# Also render high-res PNGs of sections if needed for reference or background
print("Done asset extraction!")
