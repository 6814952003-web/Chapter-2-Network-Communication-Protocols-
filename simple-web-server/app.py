from http.server import SimpleHTTPRequestHandler, HTTPServer
import urllib.parse
import html

class SimpleServer(SimpleHTTPRequestHandler):
    def do_GET(self):
        # แยกพารามิเตอร์จาก URL
        parsed_path = urllib.parse.urlparse(self.path)
        params = urllib.parse.parse_qs(parsed_path.query)
        msg = params.get("msg", ["Hello, World! V2"])[0]

        # ส่งคำตอบกลับ
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        response = f"<html><body><h1>{html.escape(msg)}</h1></body></html>"
        self.wfile.write(response.encode("utf-8"))

if __name__ == "__main__":
    httpd = HTTPServer(("", 8000), SimpleServer)
    print("Server running on port 8000...", flush=True)
    httpd.serve_forever()