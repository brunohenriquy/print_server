from flask import Flask
import cups
import os

app = Flask(__name__)

SERVER_PORT = int(os.environ.get("SERVER_PORT", "5000"))
CUPS_SERVER = os.environ.get("CUPS_SERVER", "localhost")
CUPS_PORT = int(os.environ.get("CUPS_PORT", "631"))
PRINTER_NAME = os.environ.get("PRINTER_NAME")
PDF_PATH = "/app/print.pdf"

@app.route("/print", methods=["GET"])
def print_pdf():
    if not os.path.exists(PDF_PATH):
        return "PDF file not found.\n", 404

    try:
        cups.setServer(f"{CUPS_SERVER}:{CUPS_PORT}")
        conn = cups.Connection(host=CUPS_SERVER, port=CUPS_PORT)

        printers = conn.getPrinters()

        if not PRINTER_NAME:
            return "PRINTER_NAME environment variable is not set.\n", 500

        if PRINTER_NAME not in printers:
            available = ", ".join(printers.keys())
            return f"Printer '{PRINTER_NAME}' not found. Available: {available}\n", 404

        conn.printFile(PRINTER_NAME, PDF_PATH, "Print Job", {})
        return f"Sent to printer '{PRINTER_NAME}' successfully.\n"

    except RuntimeError as e:
        return f"CUPS error: {str(e)}\n", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=SERVER_PORT)
