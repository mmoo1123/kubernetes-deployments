import json
import os

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from app import calculate_order_total


class RequestHandler(BaseHTTPRequestHandler):

    def send_json(self, status_code, data):
        response = json.dumps(
            data,
            separators=(",", ":")
        ).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/health":
            self.send_json(200, {"status": "ok"})
            return

        if parsed.path == "/calculate":
            params = parse_qs(parsed.query)

            try:
                price = int(params["unit_price_cents"][0])
                quantity = int(params["quantity"][0])

                discount = int(
                    params.get("discount_percent", ["0"])[0]
                )

                total = calculate_order_total(
                    price,
                    quantity,
                    discount,
                )

                self.send_json(200, {"total_cents": total})

            except (KeyError, ValueError):
                self.send_json(
                    400,
                    {"error": "Invalid order parameters"}
                )

            return

        self.send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    port = int(os.getenv("APP_PORT", "8000"))

    server = ThreadingHTTPServer(
        ("0.0.0.0", port),
        RequestHandler,
    )

    print(f"Application listening on port {port}")

    server.serve_forever()
