import os
import shutil

ASSET_MAP = {
    "hero-bg.png": "26c3453b66e1d39bf0feb2bce7ee479faf9eca94.png",
    "host-sanjay.png": "189760a0bc3c6e3e86a53aa3158407405fa9e841.png",
    "episode-1.png": "3672c4307973dcfd43c9682b3176030adfa538c3.png",
    "episode-2.png": "6a8da30032e1398e1b109ec12ad0973560bac966.png",
    "episode-3.png": "6e404de92b7186f5584bbabd7d10597aa43694eb.png",
    "reel-1.png": "f2bebc8338f4f53e422c75b7f02f6a70f420378b.png",
    "reel-2.png": "39b9d29e5fd1154357cd418c4cce36ba02776d04.png",
    "reel-3.png": "db1fad316df72ed4a32a5e566f450c6bd5a9d076.png",
    "reel-4.png": "cdc052d3d7173088873016d9dd8cb4c222a74500.png",
    "philosophy-bg.png": "41f3c119c7da123141a54da7a27c9b2a8b36d3f4.png",
    "partner-bg.png": "a3ab0b7bc84840dddfd6c08cadb91aecbd7d7075.png",
    "logo-mark.png": "43a7815dafcd18def78fe87171e12e93024c8752.png",
    "logo-full.png": "3d3a574f406f5766313ace9002348fbd71b987fa.png",
}

src_dir = "public/assets/images"
dst_dir = "public/assets"
os.makedirs(dst_dir, exist_ok=True)

for friendly_name, raw_name in ASSET_MAP.items():
    src = os.path.join(src_dir, raw_name)
    dst = os.path.join(dst_dir, friendly_name)
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"Copied {friendly_name} ({os.path.getsize(dst)} bytes)")
    else:
        print(f"Missing {src}")
