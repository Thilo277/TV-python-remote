from http.server import BaseHTTPRequestHandler, HTTPServer, SimpleHTTPRequestHandler
from evdev import UInput, ecodes as e

ui = UInput()

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers['Content-Length'])
        key_number = int(self.rfile.read(length).decode("utf-8"))
        print(key_number)
        self.send_response(200)
        self.wfile.write("OK".encode("utf-8"))
        ui.write(e.EV_KEY, key_number, 1)
        ui.write(e.EV_KEY, key_number, 0)
        ui.syn()

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        f = open("index.html")
        self.wfile.write(bytes(f.read(), "utf8"))

with HTTPServer(('', 8080), handler) as server:
    server.serve_forever()