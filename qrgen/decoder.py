import cv2
import sys
import os

def decode_qr(image_path):
    """
    Reads an image file and decodes the QR code data within it.
    """
    # 1. Verify the file actually exists
    if not os.path.exists(image_path):
        print(f"❌ Error: The file '{image_path}' was not found.", file=sys.stderr)
        sys.exit(1)

    try:
        # 2. Load the image using OpenCV
        img = cv2.imread(image_path)
        
        if img is None:
            print(f"❌ Error: Could not read '{image_path}'. Is it a valid image format?", file=sys.stderr)
            sys.exit(1)

        # 3. Initialize OpenCV's QR Code detector
        detector = cv2.QRCodeDetector()

        # 4. Detect and decode the QR code
        data, bbox, _ = detector.detectAndDecode(img)

        # 5. Output the results
        if data:
            print("\n✅ QR Code successfully decoded!")
            print("-" * 40)
            print(f"📂 File: {image_path}")
            print(f"📄 Data: {data}")
            print("-" * 40 + "\n")
            return data
        else:
            print(f"⚠️ No readable QR Code found in '{image_path}'.")
            
    except Exception as e:
        print(f"❌ An error occurred while decoding: {e}", file=sys.stderr)
        sys.exit(1)