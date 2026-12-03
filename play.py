from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
import webbrowser


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def create_server():
    handler = partial(QuietHandler, directory=str(Path(__file__).resolve().parent))
    return ThreadingHTTPServer(("127.0.0.1", 0), handler)


def main():
    server = create_server()
    url = f"http://127.0.0.1:{server.server_port}/"
    print(f"Twilight Realm is running at {url}")
    print("Press Ctrl+C to stop the local server.")
    if not webbrowser.open(url):
        print(f"Open this address in your browser: {url}", file=sys.stderr)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nTwilight Realm stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
