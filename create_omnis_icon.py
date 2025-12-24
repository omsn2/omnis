"""Create Omnis icon with 'O' letter."""
from PIL import Image, ImageDraw, ImageFont
import os

def create_omnis_icon():
    """Create a modern icon with 'O' for Omnis."""
    # Create a 256x256 image with transparent background
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Modern gradient colors (blue to purple)
    # Draw background circle with gradient effect
    center = size // 2
    radius = 110
    
    # Draw outer glow
    for i in range(5):
        glow_radius = radius + 15 - i * 3
        glow_alpha = 30 - i * 5
        draw.ellipse(
            [center - glow_radius, center - glow_radius, 
             center + glow_radius, center + glow_radius],
            fill=(100, 80, 200, glow_alpha)
        )
    
    # Draw main circle with gradient (purple to blue)
    draw.ellipse(
        [center - radius, center - radius, center + radius, center + radius],
        fill=(88, 86, 214, 255)  # Purple
    )
    
    # Draw inner highlight for depth
    highlight_radius = radius - 10
    draw.ellipse(
        [center - highlight_radius, center - highlight_radius + 20,
         center + highlight_radius, center + highlight_radius + 20],
        fill=(120, 110, 230, 100)
    )
    
    # Draw the letter 'O' in white
    try:
        # Try to use a nice font
        font_size = 140
        try:
            font = ImageFont.truetype("segoeui.ttf", font_size)
        except:
            try:
                font = ImageFont.truetype("arial.ttf", font_size)
            except:
                font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()
    
    # Draw 'O' centered
    text = "O"
    
    # Get text bounding box
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Calculate position to center text
    text_x = (size - text_width) // 2 - bbox[0]
    text_y = (size - text_height) // 2 - bbox[1] - 5
    
    # Draw text shadow for depth
    shadow_offset = 3
    draw.text(
        (text_x + shadow_offset, text_y + shadow_offset),
        text,
        font=font,
        fill=(0, 0, 0, 80)
    )
    
    # Draw main text
    draw.text(
        (text_x, text_y),
        text,
        font=font,
        fill=(255, 255, 255, 255)
    )
    
    # Save as ICO with multiple sizes
    icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    icon_path = os.path.join('assets', 'icon.ico')
    
    # Create assets directory if it doesn't exist
    os.makedirs('assets', exist_ok=True)
    
    # Save the icon
    img.save(icon_path, format='ICO', sizes=icon_sizes)
    print(f"✅ Omnis icon created: {icon_path}")
    print(f"   Icon features:")
    print(f"   - Letter: 'O' for Omnis")
    print(f"   - Colors: Purple/Blue gradient")
    print(f"   - Style: Modern, professional")
    print(f"   - Sizes: {', '.join([f'{s[0]}x{s[1]}' for s in icon_sizes])}")

if __name__ == '__main__':
    create_omnis_icon()
