import pandas as pd
from pathlib import Path
from PIL import Image, ImageDraw
import random

# Folder paths
data_path = Path("data")
images_path = data_path / "images"
images_path.mkdir(parents=True, exist_ok=True)

# Sample products
products = [
    {"name": "Blue Shirt", "price": 45, "eco_friendly": True},
    {"name": "Red Shirt", "price": 30, "eco_friendly": False},
    {"name": "Green Shirt", "price": 50, "eco_friendly": True},
    {"name": "Yellow Pants", "price": 60, "eco_friendly": False},
]

# Generate dummy images
for i, prod in enumerate(products):
    img = Image.new("RGB", (200, 200), color=(random.randint(0,255), random.randint(0,255), random.randint(0,255)))
    d = ImageDraw.Draw(img)
    d.text((10, 90), prod["name"], fill=(255,255,255))
    img_path = images_path / f"product_{i}.png"
    img.save(img_path)
    prod["image_path"] = str(img_path)

# Save CSV
df = pd.DataFrame(products)
df.to_csv(data_path / "products.csv", index=False)
print("Dummy dataset created with images and products.csv")
