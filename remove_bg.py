"""PICO Pet · 抠图脚本（本地 rembg，不依赖 CLI）"""
import sys
from pathlib import Path
from rembg import remove
from PIL import Image

def remove_bg(input_path: str, output_path: str):
    img = Image.open(input_path)
    out = remove(img)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    out.save(output_path)
    print(f"OK {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python remove_bg.py <input> <output>")
        sys.exit(1)
    remove_bg(sys.argv[1], sys.argv[2])
