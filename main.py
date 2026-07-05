import qrcode
text=input("Enter your Link here: ")
qr=qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(text)
qr.make(fit=True)
img=qr.make_image(fill_color="black",back_color="white")
img.save("qr.png")
#test1