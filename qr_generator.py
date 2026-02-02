#!/usr/bin/env python3
import sys
import qrcode
import qrcode.image.svg

if len(sys.argv) == 1:
	print("Lütfen qr kod oluşturalacak metni verin")
	print("Örn: python qr_generator.py url"); exit()

# QR kodu için URL
url = sys.argv[1]

# SVG formatında QR kodu oluşturma
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

qr.add_data(url)
qr.make(fit=True)

# SVG formatında bir resim oluşturma
img = qr.make_image(image_factory=qrcode.image.svg.SvgImage)

# QR kodunu bir dosya olarak kaydetme
img.save("qrcode.svg")
