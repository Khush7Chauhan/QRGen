import argparse
import sys

from .generator import generate_qr

def add_common_arguments(parser):
    """Adds styling and output arguments common to all QR code types."""
    parser.add_argument("-o", "--output", default="qrcode.png", help="Output file path (default: qrcode.png)")
    parser.add_argument("--fill", default="black", help="Front color of the modules (default: black)")
    parser.add_argument("--bg", default="white", help="Background color (default: white)")
    parser.add_argument("--size", type=int, default=10, help="Size of each individual square module")
    parser.add_argument("--border", type=int, default=4, help="Thickness of the white border margin")

def main():
    parser = argparse.ArgumentParser(
        prog="qrgen", 
        description="QRGen: Generate, customize, and manage QR codes from the terminal."
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available generation modes")
    subparsers.required = True

    text_parser = subparsers.add_parser("text", help="Generate a QR code for plain text or a URL")
    text_parser.add_argument("data", help="The text or URL to encode")
    add_common_arguments(text_parser)

    wifi_parser = subparsers.add_parser("wifi", help="Generate a Wi-Fi login QR code")
    wifi_parser.add_argument("--ssid", required=True, help="The Wi-Fi network name")
    wifi_parser.add_argument("--password", default="", help="The Wi-Fi password")
    wifi_parser.add_argument("--security", choices=["WPA", "WEP", "nopass"], default="WPA", help="Security type (WPA, WEP, or nopass)")
    add_common_arguments(wifi_parser)

    args = parser.parse_args()

    qr_data = ""
    if args.command == "text":
        qr_data = args.data
        print(f" Generating Text/URL QR Code...")

    elif args.command == "wifi":
        qr_data = f"WIFI:S:{args.ssid};T:{args.security};P:{args.password};;"
        print(f" Generating Wi-Fi QR Code for network '{args.ssid}'...")

    generate_qr(
        data=qr_data,
        outputFile=args.output,
        fillColor=args.fill,
        backColor=args.bg,
        border=args.border,
        boxSize=args.size
    )

if __name__ == "__main__":
    main()