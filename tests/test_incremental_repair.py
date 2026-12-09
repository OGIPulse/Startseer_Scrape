import base64
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import crawler


class IncrementalArchiveRepairTests(unittest.TestCase):
    def test_octet_stream_from_kb_attachment_path_is_attachment(self):
        category = crawler.classify_asset(
            "https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/example.png",
            "application/octet-stream",
        )
        self.assertEqual(category, "attachments")

    def test_html_page_is_not_classified_as_downloadable_media(self):
        category = crawler.classify_asset(
            "https://kb.solo.cloud/Export+Data", "text/html; charset=utf-8"
        )
        self.assertIsNone(category)

    def test_inline_png_data_recovered_from_legacy_url_joined_path(self):
        # Minimal PNG-signature payload; the extractor's job is to preserve the
        # embedded bytes and avoid treating the base64 as a remote KB URL.
        payload = b"\x89PNG\r\n\x1a\n" + b"archive-inline-test"
        encoded = base64.b64encode(payload).decode("ascii")
        fake_url = "https://kb.solo.cloud/" + encoded
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(crawler, "OUTPUT", Path(tmp)), \
                 patch.object(crawler, "ASSET_RECORDS", []), \
                 patch.object(crawler, "SAVED_ASSET_URLS", set()):
                self.assertTrue(crawler.save_inline_image_asset(fake_url))
                records = crawler.ASSET_RECORDS
                self.assertEqual(len(records), 1)
                self.assertEqual(records[0]["status"], "saved_inline")
                saved = Path(tmp) / records[0]["path"]
                self.assertEqual(saved.read_bytes(), payload)


if __name__ == "__main__":
    unittest.main()
