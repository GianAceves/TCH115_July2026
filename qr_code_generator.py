# Gian Aceves 7/28/2026
# TCH115
# QR Code Generator
# total time to build: 4 hours, including testing, installing imports(qrcode)
# studying new docutmentation from git and PyPi, debugging and overcoming learning hurdles

import qrcode
Data = input('Enter the text or URL: ').strip()
filename = input('Enter the filename: ').strip()
qr = qrcode.QRCode(box_size=10, border=4)
qr.add_data(Data)
#qr.make(fill_color=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save(f"{filename}.png")
print(f"QR code saved as {filename}.png")
