import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import requests

cache = {}


class ProxyHandler(BaseHTTPRequestHandler):
    origin = ""

    def do_GET(self):
        url = self.origin + self.path

        if url not in cache:
            cache[url] = requests.get(url, timeout=60)
            state = "MISS"
        else:
            state = "HIT"

        response = cache[url]

        body = response.content

        self.send_response(response.status_code)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Cache", state)
        self.end_headers()
        self.wfile.write(body)


class CachingProxy:
    def __init__(self, port, origin):
        self.port = port
        self.origin = origin.rstrip("/")

    def start(self):
        print(self.origin)
        ProxyHandler.origin = self.origin
        print(f"running server {self.origin} http://localhost:{self.port}")
        with ThreadingHTTPServer(("127.0.0.1", self.port), ProxyHandler) as server:
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                print("\nStopped")


def main():

    parser = argparse.ArgumentParser(prog="caching-proxy")
    parser.add_argument("--port", type=int)
    parser.add_argument("--origin", type=str)
    parser.add_argument("--clear_cache", action="store_true")

    try:
        args = parser.parse_args()
    except SystemExit:
        return

    if args.clear_cache:
        global cache
        cache = {}

    elif args.origin and args.port:
        CachingProxy(args.port, args.origin).start()
    else:
        return


if __name__ == "__main__":
    main()
