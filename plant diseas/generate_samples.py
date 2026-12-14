"""
Generate sample leaf images for interactive demonstration
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFilter

os.makedirs('static/images/samples', exist_ok=True)
os.makedirs('static/uploads', exist_ok=True)

def create_leaf_base(bg_color=(245, 247, 245), leaf_color=(45, 145, 55)):
    img = Image.new('RGB', (400, 400), bg_color)
    draw = ImageDraw.Draw(img)

    # Draw elliptical leaf shape with pointed tip
    points = []
    center_x, center_y = 200, 200
    for deg in range(0, 360, 5):
        rad = math.radians(deg)
        # Leaf oval profile
        rx = 110 * math.sin(rad)
        ry = 160 * math.cos(rad) * (1 - 0.3 * math.sin(rad))
        points.append((center_x + rx, center_y + ry))
    
    draw.polygon(points, fill=leaf_color)

    # Draw central vein
    draw.line([(200, 50), (200, 360)], fill=(75, 175, 70), width=4)

    # Lateral veins
    for y in range(90, 330, 25):
        offset = int(math.sin((y - 90) / 240.0 * math.pi) * 80)
        draw.line([(200, y), (200 - offset, y - 25)], fill=(65, 160, 60), width=2)
        draw.line([(200, y), (200 + offset, y - 25)], fill=(65, 160, 60), width=2)

    return img, draw

# 1. Healthy Tomato Leaf
img_healthy, draw_h = create_leaf_base(leaf_color=(38, 140, 52))
# Add subtle natural texture
img_healthy = img_healthy.filter(ImageFilter.SMOOTH)
img_healthy.save('static/images/samples/healthy_leaf.jpg', quality=95)

# 2. Early Blight (Target Spots with chlorotic yellow halo)
img_blight, draw_b = create_leaf_base(leaf_color=(45, 130, 50))
# Yellow chlorosis zones
for spot in [(160, 150), (240, 220), (180, 280), (230, 140)]:
    sx, sy = spot
    # Chlorotic yellow halo
    draw_b.ellipse([sx - 28, sy - 28, sx + 28, sy + 28], fill=(195, 185, 45))
    # Concentric brown rings
    draw_b.ellipse([sx - 18, sy - 18, sx + 18, sy + 18], fill=(105, 55, 25))
    draw_b.ellipse([sx - 11, sy - 11, sx + 11, sy + 11], fill=(145, 80, 35))
    draw_b.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(65, 30, 15))

img_blight = img_blight.filter(ImageFilter.SMOOTH_MORE)
img_blight.save('static/images/samples/early_blight_leaf.jpg', quality=95)

# 3. Powdery Mildew
img_mildew, draw_m = create_leaf_base(leaf_color=(40, 125, 50))
# Powdery white patches
for _ in range(35):
    px = random.randint(130, 270)
    py = random.randint(90, 310)
    pr = random.randint(8, 22)
    # Check if roughly inside leaf
    if (px - 200)**2 / (90**2) + (py - 200)**2 / (140**2) <= 1:
        draw_m.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(225, 230, 225))

img_mildew = img_mildew.filter(ImageFilter.GaussianBlur(radius=2))
img_mildew.save('static/images/samples/powdery_mildew_leaf.jpg', quality=95)

# 4. Common Rust
img_rust, draw_r = create_leaf_base(leaf_color=(50, 125, 45))
# Orange cinnamon pustules
for _ in range(50):
    rx = random.randint(120, 280)
    ry = random.randint(80, 320)
    if (rx - 200)**2 / (90**2) + (ry - 200)**2 / (140**2) <= 1:
        draw_r.ellipse([rx - 6, ry - 4, rx + 6, ry + 4], fill=(195, 90, 20))
        draw_r.ellipse([rx - 3, ry - 2, rx + 3, ry + 2], fill=(140, 50, 10))

img_rust = img_rust.filter(ImageFilter.SMOOTH)
img_rust.save('static/images/samples/rust_leaf.jpg', quality=95)

print("Sample images generated successfully.")
