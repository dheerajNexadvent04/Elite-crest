import os
from PIL import Image

for f in sorted(os.listdir('assets')):
    path = os.path.join('assets', f)
    if os.path.isfile(path) and f.endswith(('.png', '.jpg', '.webp')):
        with Image.open(path) as img:
            print(f"{f:20s}: {img.size[0]}x{img.size[1]} ({os.path.getsize(path)/1024:.1f} KB)")
