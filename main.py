import argparse

import qrcode


def main():
    parser = argparse.ArgumentParser(description="Generate QR codes")
    parser.add_argument("data", help="Data to encode (URL, text, etc.)")
    parser.add_argument(
        "-o",
        "--output",
        default="qrcode.png",
        help="Output filename (default: qrcode.png)",
    )
    parser.add_argument(
        "--version",
        type=int,
        default=1,
        choices=range(1, 41),
        help="QR version 1-40 (default: 1)",
    )
    parser.add_argument(
        "--error-correction",
        choices=["L", "M", "Q", "H"],
        default="L",
        help="Error correction level (default: L)",
    )
    parser.add_argument(
        "--box-size",
        type=int,
        default=10,
        help="Size of each box in pixels (default: 10)",
    )
    parser.add_argument(
        "--border", type=int, default=4, help="Border thickness in boxes (default: 4)"
    )
    parser.add_argument(
        "--fill-color", default="black", help="Fill color (default: black)"
    )
    parser.add_argument(
        "--back-color", default="white", help="Background color (default: white)"
    )

    args = parser.parse_args()

    error_correction_map = {
        "L": qrcode.constants.ERROR_CORRECT_L,
        "M": qrcode.constants.ERROR_CORRECT_M,
        "Q": qrcode.constants.ERROR_CORRECT_Q,
        "H": qrcode.constants.ERROR_CORRECT_H,
    }

    qr = qrcode.QRCode(
        version=args.version,
        error_correction=error_correction_map[args.error_correction],
        box_size=args.box_size,
        border=args.border,
    )

    qr.add_data(args.data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=args.fill_color, back_color=args.back_color)
    img.save(args.output)

    print(f"QR code generated and saved as {args.output}")


if __name__ == "__main__":
    main()
