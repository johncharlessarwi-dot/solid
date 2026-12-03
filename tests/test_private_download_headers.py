import unittest

from flask import Response

from app.utils import secure_private_download


class PrivateDownloadHeaderTests(unittest.TestCase):
    def test_private_document_responses_are_not_cached(self):
        response = secure_private_download(Response("private document"))
        self.assertEqual(response.headers["Cache-Control"], "private, no-store")

    def test_private_document_responses_disable_mime_sniffing(self):
        response = secure_private_download(Response("private document"))
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")

    def test_existing_download_headers_are_preserved(self):
        response = Response("private document", headers={"Content-Disposition": "attachment; filename=record.pdf"})
        secure_private_download(response)
        self.assertEqual(response.headers["Content-Disposition"], "attachment; filename=record.pdf")


if __name__ == "__main__":
    unittest.main()
