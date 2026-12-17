import socket
import threading
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import urlopen

from preview import create_server


class PreviewServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        web_dir = Path(__file__).resolve().parents[1]
        cls.server = create_server(web_dir, requested_port=0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        host, port = cls.server.server_address[:2]
        cls.base_url = f"http://{host}:{port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def test_serves_homepage(self):
        with urlopen(self.base_url + "/") as response:
            body = response.read().decode("utf-8")

        self.assertEqual(response.status, 200)
        self.assertIn("BINASH IMPEX", body)

    def test_serves_assets_without_caching(self):
        with urlopen(self.base_url + "/assets/css/luxury-atelier.css") as response:
            body = response.read()

        self.assertEqual(response.status, 200)
        self.assertIn("no-store", response.headers["Cache-Control"])
        self.assertTrue(body)

    def test_missing_page_returns_not_found(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.base_url + "/does-not-exist.html")

        self.assertEqual(error.exception.code, 404)
        body = error.exception.read().decode("utf-8")
        self.assertIn("Piece Not Located", body)

    def test_explicit_port_conflict_is_reported(self):
        port = self.server.server_address[1]

        with self.assertRaisesRegex(OSError, f"127.0.0.1:{port}"):
            create_server(Path(__file__).resolve().parents[1], requested_port=port)

    def test_default_port_conflict_falls_back_to_ephemeral_port(self):
        with socket.socket() as occupied_socket:
            occupied_socket.bind(("127.0.0.1", 0))
            occupied_socket.listen()
            occupied_port = occupied_socket.getsockname()[1]

            with patch("preview.DEFAULT_PORTS", (occupied_port,)):
                server = create_server(
                    Path(__file__).resolve().parents[1],
                )

        try:
            self.assertNotEqual(server.server_address[1], occupied_port)
            self.assertGreater(server.server_address[1], 0)
        finally:
            server.server_close()


if __name__ == "__main__":
    unittest.main()
