import qrcode
from PIL import Image, ImageDraw
from config import PROFILE_URL, QR_COLOR, QR_BG

# QR Setup
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=4
)
qr.add_data(PROFILE_URL)
qr.make(fit=True)

# QR Image with cyber colors
qr_img = qr.make_image(fill_color=QR_COLOR, back_color=QR_BG).convert("RGB")
qr_width, qr_height = qr_img.size

# Logo setup
logo = Image.open("logo.png").convert("RGBA")
logo_size = qr_width // 4
logo = logo.resize((logo_size, logo_size))

# Circular mask for logo
mask = Image.new("L", (logo_size, logo_size), 0)
draw = ImageDraw.Draw(mask)
draw.ellipse((0, 0, logo_size, logo_size), fill=255)

# Paste logo at center
pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
qr_img.paste(logo, pos, mask=mask)

# Save final QR
qr_img.save("final_cyber_qr.png", dpi=(300,300))
print("✅ Cyber-style QR generated: final_cyber_qr.png")
