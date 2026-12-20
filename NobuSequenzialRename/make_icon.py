from PIL import Image, ImageDraw, ImageFont
import os

def make_icon(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    s = size

    # ── Background rounded square ──
    radius = s * 0.22
    bg_color = (26, 26, 46, 255)          # dark navy

    def rounded_rect(draw, xy, radius, fill):
        x0, y0, x1, y1 = xy
        r = int(radius)
        draw.rectangle([x0 + r, y0, x1 - r, y1], fill=fill)
        draw.rectangle([x0, y0 + r, x1, y1 - r], fill=fill)
        draw.ellipse([x0, y0, x0 + 2*r, y0 + 2*r], fill=fill)
        draw.ellipse([x1 - 2*r, y0, x1, y0 + 2*r], fill=fill)
        draw.ellipse([x0, y1 - 2*r, x0 + 2*r, y1], fill=fill)
        draw.ellipse([x1 - 2*r, y1 - 2*r, x1, y1], fill=fill)

    rounded_rect(d, (0, 0, s - 1, s - 1), radius, bg_color)

    # ── Letter N ──
    lw = max(2, int(s * 0.10))
    pad = int(s * 0.22)
    top = int(s * 0.18)
    bot = int(s * 0.82)
    mid_x = s // 2
    left_x = pad
    right_x = s - pad
    white = (232, 244, 248, 255)

    # Left vertical
    d.line([(left_x, top), (left_x, bot)], fill=white, width=lw)
    # Diagonal
    d.line([(left_x, top), (right_x, bot)], fill=white, width=lw)
    # Right vertical
    d.line([(right_x, top), (right_x, bot)], fill=white, width=lw)

    # ── Accent dot (cyan) ──
    dot_r = max(2, int(s * 0.07))
    cyan = (79, 195, 247, 255)
    d.ellipse([right_x - dot_r, top - dot_r - int(s*0.04),
               right_x + dot_r, top + dot_r - int(s*0.04)], fill=cyan)

    # ── Three small dots (sequence indicator) ──
    sr = max(1, int(s * 0.04))
    dot_y = int(s * 0.88)
    for i, alpha in enumerate([255, 180, 100]):
        cx = int(s * 0.35) + i * int(s * 0.15)
        c = (79, 195, 247, alpha)
        d.ellipse([cx - sr, dot_y - sr, cx + sr, dot_y + sr], fill=c)

    return img


sizes = [16, 24, 32, 48, 64, 128, 256]
frames = [make_icon(s) for s in sizes]
frames[0].save(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "NobuSequenzialRename.ico"),
    format="ICO",
    sizes=[(s, s) for s in sizes],
    append_images=frames[1:]
)
print("ICO creato con successo")
