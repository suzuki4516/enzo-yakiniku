from PIL import Image
import os

images_dir = "images"

print("画像サイズチェック:")
print("-" * 60)

for filename in sorted(os.listdir(images_dir)):
    if filename.endswith('.jpg'):
        filepath = os.path.join(images_dir, filename)
        try:
            with Image.open(filepath) as img:
                width, height = img.size
                file_size = os.path.getsize(filepath) / 1024  # KB
                print(f"{filename:30} {width:4}x{height:4} ({file_size:6.1f} KB)")
        except Exception as e:
            print(f"{filename:30} エラー: {e}")
