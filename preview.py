import argparse
import socket
import sys
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


DEFAULT_PORTS = (3000, 5000, 5500, 8000, 8081, 8888, 9000)


class PreviewHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)

        not_found_page = Path(self.directory) / "404.html"
        try:
            content = not_found_page.read_bytes()
        except FileNotFoundError:
            return super().send_error(code, message, explain)

        self.send_response(code, message)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(content)


class PreviewHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = False

    def server_bind(self):
        if sys.platform == "win32":
            self.socket.setsockopt(
                socket.SOL_SOCKET,
                socket.SO_EXCLUSIVEADDRUSE,
                1,
            )
        super().server_bind()


def create_server(web_dir, requested_port=None):
    handler = partial(PreviewHandler, directory=str(web_dir))
    ports = (requested_port,) if requested_port is not None else (*DEFAULT_PORTS, 0)

    for port in ports:
        httpd = PreviewHTTPServer(
            ("127.0.0.1", port),
            handler,
            bind_and_activate=False,
        )
        try:
            httpd.server_bind()
            httpd.server_activate()
            return httpd
        except OSError as error:
            httpd.server_close()
            if requested_port is not None:
                raise OSError(
                    f"Could not start preview server on 127.0.0.1:{port}: {error}"
                ) from error

    raise OSError("Could not find an available local port for the preview server.")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Serve the BINASH IMPEX site locally.")
    parser.add_argument(
        "--port",
        type=int,
        help="port to bind (default: try common development ports, then an ephemeral port)",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="start the server without opening a browser",
    )
    args = parser.parse_args(argv)
    if args.port is not None and not 0 <= args.port <= 65535:
        parser.error("--port must be between 0 and 65535")
    return args


def main(argv=None):
    args = parse_args(argv)
    web_dir = Path(__file__).resolve().parent
    httpd = create_server(web_dir, args.port)
    host, port = httpd.server_address[:2]
    url = f"http://{host}:{port}/"

    print("=" * 68)
    print("  BINASH IMPEX - Haute Couture & Ready-to-Wear Flagship")
    print(f"  Serving files from: {web_dir}")
    print(f"  Local URL:          {url}")
    print("  Press Ctrl+C to stop the server.")
    print("=" * 68, flush=True)

    try:
        if not args.no_browser and not webbrowser.open(url):
            print(
                f"Could not open a browser automatically. Open {url} manually.",
                file=sys.stderr,
            )
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
