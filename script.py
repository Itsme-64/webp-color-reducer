from PIL import Image
import os
import sys

def hex_to_rgba(hex_color):
    hex_color = hex_color.lstrip('#')
    if len(hex_color) == 6:
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        return (r, g, b, 255)
    elif len(hex_color) == 8:
        r, g, b, a = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4, 6))
        return (r, g, b, a)
    else:
        raise ValueError(f"Invalid hex color: {hex_color}")

def color_distance(c1, c2):
    return sum((a - b) ** 2 for a, b in zip(c1, c2))  # Euclidean (no sqrt for speed)

def find_closest_color(color, palette):
    return min(palette, key=lambda c: color_distance(color, c))

def reduce_colors(image_path, output_path, whitelist_hex):
    # Convert whitelist to RGBA tuples
    whitelist = [hex_to_rgba(c) for c in whitelist_hex]

    img = Image.open(image_path).convert("RGBA")
    pixels = img.load()
    width, height = img.size

    for y in range(height):
        for x in range(width):
            current = pixels[x, y]
            if current not in whitelist:
                closest = find_closest_color(current, whitelist)
                pixels[x, y] = closest

    img.save(output_path, "WEBP", lossless=True, quality=100, method=6)
    print(f"Saved reduced-color image to {output_path}")
    
if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python script.py input.webp output.webp")
        sys.exit(1)

    # Path of the script itself
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Build full paths relative to the script
    input_path = os.path.join(script_dir, sys.argv[1])
    output_path = os.path.join(script_dir, sys.argv[2])

    # Customize your whitelist here
    whitelist_colors = [
        "#5c7587",   # one of my favorite colors...   
        "#e16161",   # one of my favorite colors...           
        "#00000000", # transparent
    ]

    reduce_colors(input_path, output_path, whitelist_colors)