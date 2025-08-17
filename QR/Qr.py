import qrcode

def generate_qr_code(data, filename='qrcode.png'):
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create and save the image
    img = qr.make_image(fill='black', back_color='white')
    img.save(filename)
    print(f'QR Code saved as {filename}')

# Example usage
data = "https://apps.apple.com/us/app/candy-crush-saga/id553834731"
generate_qr_code(data)