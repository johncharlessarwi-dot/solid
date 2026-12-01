import tempfile
import unittest
from pathlib import Path

from flask import Flask

from app.utils import allowed_file, resolve_upload_directory


class UploadPathTests(unittest.TestCase):
    def test_valid_nested_directory(self):
        with tempfile.TemporaryDirectory() as root:
            target = resolve_upload_directory(root, "orders/JOA-123")
            self.assertTrue(target.is_relative_to(Path(root).resolve()))
            self.assertEqual(target.name, "JOA-123")

    def test_rejects_traversal_absolute_and_empty_paths(self):
        with tempfile.TemporaryDirectory() as root:
            for folder in ("../outside", "", "/tmp", "orders/../../../outside"):
                with self.subTest(folder=folder), self.assertRaises(ValueError):
                    resolve_upload_directory(root, folder)

    def test_does_not_create_directories_during_validation(self):
        with tempfile.TemporaryDirectory() as root:
            path = resolve_upload_directory(root, "orders/123")
            self.assertFalse(path.exists())


class UploadPathRegression_10 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError): resolve_upload_directory(root, 'orders/\\x00evil')


class UploadPathRegression_11 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError): resolve_upload_directory(root, 'orders/./123')


class UploadPathRegression_12 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError): resolve_upload_directory(root, 'orders//123')


class UploadPathRegression_13 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError): resolve_upload_directory(root, 'orders/')


class UploadPathRegression_14 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError): resolve_upload_directory(root, r'orders\\..\\escape')


class UploadPathRegression_15 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError): resolve_upload_directory(root, 'orders/../other')


class UploadPathRegression_16 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError): resolve_upload_directory(root, '   ')


class UploadPathRegression_17 (unittest.TestCase):
    def test_path(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(resolve_upload_directory(root, 'orders/2026/order_1').name, 'order_1')


class AllowedUploadFilenameTests(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config["ALLOWED_EXTENSIONS"] = {"pdf", "docx", "jpg", "jpeg", "png", "zip"}

    def test_accepts_allowed_extensions_case_insensitively(self):
        with self.app.app_context():
            for filename in ("report.pdf", "Photo.JPG", "archive.zip", "folder/contract.docx"):
                with self.subTest(filename=filename):
                    self.assertTrue(allowed_file(filename))

    def test_rejects_missing_or_empty_basenames_and_extensions(self):
        with self.app.app_context():
            for filename in ("", "report", ".pdf", "folder/.pdf", "report.", "   .pdf", "report.exe"):
                with self.subTest(filename=filename):
                    self.assertFalse(allowed_file(filename))

    def test_rejects_non_string_and_nul_containing_filenames(self):
        with self.app.app_context():
            for filename in (None, 123, b"report.pdf", "report\\x00.pdf"):
                with self.subTest(filename=filename):
                    self.assertFalse(allowed_file(filename))


if __name__ == "__main__":
    unittest.main()
