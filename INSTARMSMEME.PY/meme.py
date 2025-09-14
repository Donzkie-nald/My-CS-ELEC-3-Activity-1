
from PIL import Image, ImageDraw, ImageFont

# Open your image
img = Image.open("excited_girl (2).jpg")
draw = ImageDraw.Draw(img)

# Dynamically adjust font size based on image width
def get_scaled_font(font_name, base_width, scale_factor=15):
    font_size = base_width // scale_factor
    try:
        return ImageFont.truetype(font_name, font_size)
    except:
        return ImageFont.truetype("arial.ttf", font_size)

# Load font
font = get_scaled_font("impact.ttf", img.width)

# Function to draw text with outline
def draw_text_with_outline(text, position, font, text_color="white", outline_color="black", outline_width=3):
    x, y = position
    for dx in range(-outline_width, outline_width + 1):
        for dy in range(-outline_width, outline_width + 1):
            if dx != 0 or dy != 0:
                draw.text((x + dx, y + dy), text, font=font, fill=outline_color)
    draw.text((x, y), text, font=font, fill=text_color)

# Helper function to center text
def get_text_size(text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]
    return width, height

# Add top text
top_text = "THAT FACE YOU MAKE..."
top_w, top_h = get_text_size(top_text, font)
top_x = (img.width - top_w) // 2
top_y = 40
draw_text_with_outline(top_text, (top_x, top_y), font)

# Add bottom text
bottom_text = "WHEN YOUR TEAM WINS INTRAMS 🏆🔥"
bottom_w, bottom_h = get_text_size(bottom_text, font)
bottom_x = (img.width - bottom_w) // 2
bottom_y = img.height - bottom_h - 60
draw_text_with_outline(bottom_text, (bottom_x, bottom_y), font, text_color="yellow")

# Save the meme
img.save("meme_output_final.jpg")
print("✅ Meme created successfully! Check meme_output_final.jpg")