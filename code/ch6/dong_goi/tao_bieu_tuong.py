"""Vẽ biểu tượng ứng dụng bằng Pillow: tệp .png (Qt), .ico (Windows)."""

from pathlib import Path

from PIL import Image, ImageDraw

thu_muc = Path(__file__).parent / "tai_nguyen"
anh = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
ve = ImageDraw.Draw(anh)
ve.rounded_rectangle([24, 16, 232, 240], radius=28, fill="#2F6DB5")
ve.rounded_rectangle([52, 48, 204, 208], radius=10, fill="#FFFFFF")
for y in (84, 116, 148, 180):
    ve.line([72, y, 184, y], fill="#5F6B7A", width=8)
anh.save(thu_muc / "bieu_tuong.png")
anh.save(thu_muc / "bieu_tuong.ico", sizes=[(256, 256), (48, 48), (16, 16)])
print("Đã tạo biểu tượng trong", thu_muc.name)
