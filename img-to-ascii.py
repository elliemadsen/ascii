import os
import sys
from PIL import Image, ImageDraw, ImageFont


def image_to_ascii(image_path, vertical_scale, char_set=" .:-=+*#%@"):
    output_width = 100
    img = Image.open(image_path).convert("L")
    width, height = img.size
    aspect_ratio = height / width
    output_height = int(output_width * aspect_ratio * vertical_scale)
    img = img.resize((output_width, output_height))

    pixels = img.getdata()
    ascii_art = ""
    for pixel_value in pixels:
        index = int((pixel_value / 255) * (len(char_set) - 1))
        ascii_art += char_set[index]

    formatted_ascii_art = ""
    for i in range(0, len(ascii_art), output_width):
        formatted_ascii_art += ascii_art[i : i + output_width] + "\n"

    return formatted_ascii_art


def ascii_to_image(ascii_art, font_size=10):
    lines = ascii_art.splitlines()
    font = ImageFont.truetype("Courier New.ttf", font_size)
    bbox = font.getbbox("A")
    char_width = bbox[2] - bbox[0]
    char_height = bbox[3] - bbox[1]

    img_width = char_width * len(lines[0])
    img_height = char_height * len(lines)

    img = Image.new("RGB", (img_width, img_height), "black")
    draw = ImageDraw.Draw(img)

    y = 0
    for line in lines:
        draw.text((0, y), line, fill="white", font=font)
        y += char_height

    return img


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python img-to-ascii.py <image_path>")
        sys.exit(1)

    # img -> ascii
    image_path = sys.argv[1]
    ascii_art = image_to_ascii(image_path, vertical_scale=0.5)
    print(ascii_art)

    # ascii -> img (no vertical scaling here to keep aspect ratio)
    os.makedirs("ascii", exist_ok=True)
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    output_path = os.path.join("ascii", f"{base_name}_ascii.png")

    img = ascii_to_image(image_to_ascii(image_path, vertical_scale=1.0))
    img.save(output_path)

    print(f"saved ascii image to {output_path}")
