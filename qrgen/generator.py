import qrcode # type: ignore
import sys

def generate_qr(data, outputFile="qrcode.png", fillColor="black", backColor="white", border=4, boxSize=10):
    try:
        qr = qrcode.QRCode(
            version=1,  
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=boxSize,
            border=border,
        )

        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fillColor=fillColor, backColor=backColor)
        img.save(outputFile)
        print(f" Success: QR Code saved to '{outputFile}'")
        
    except Exception as e:
        print(f" Error generating QR Code: {e}", file=sys.stderr)
        sys.exit(1)