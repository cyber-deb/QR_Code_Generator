import qrcode
from PIL import Image
text=input("Enter your Link here: ")
c=input("Do you want to add a logo(Y/N): ")
if c=='Y':
    logo_path=input("Enter logo image path: ")
    nox=logo_path.count('"')
    if nox==2:
        logo_path=logo_path[1:-1]
qr=qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(text)
qr.make(fit=True)
img=qr.make_image(fill_color="black",back_color="white").convert("RGB")
if c=='Y':
    logo=Image.open(logo_path)
    qr_width, qr_height = img.size
    logo_size = qr_width // 5
    logo = logo.resize((logo_size, logo_size))
    logo_width, logo_height = logo.size
    x = (qr_width - logo_width) // 2
    y = (qr_height - logo_height) // 2
    if logo.mode == "RGBA":
        img.paste(logo, (x, y), logo)
    else:
        img.paste(logo, (x, y))
img.show()
