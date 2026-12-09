import unittest

from archive_entities import deduplicate_video_entities


class VideoIndexDeduplicationTests(unittest.TestCase):
    def test_merge_duplicate_urls_backfills_title_and_preserves_download(self):
        url = "https://rogii-portal-prod.s3.amazonaws.com/tutorials/How_to_XYZ_import.mp4"
        records = [
            {
                "page_url": "https://kb.solo.cloud/First+Page",
                "page_title": "ROGII | Help Resources",
                "video_url": url,
                "title": "ROGII | Help Resources",
                "captions": [],
                "binary_downloaded": False,
            },
            {
                "page_url": "https://kb.solo.cloud/Second+Page",
                "page_title": "Second Page",
                "video_url": url,
                "title": "ROGII | Help Resources",
                "captions": ["https://kb.solo.cloud/captions.vtt"],
                "binary_downloaded": True,
                "local_path": "videos/media/tutorial.mp4",
                "bytes": 1234,
                "sha256": "abc",
                "binary_policy": "downloaded_within_repository_limits",
            },
        ]

        result = deduplicate_video_entities(records)

        self.assertEqual(len(result), 1)
        item = result[0]
        self.assertEqual(item["title"], "How To XYZ Import")
        self.assertEqual(
            set(item["source_pages"]),
            {"https://kb.solo.cloud/First+Page", "https://kb.solo.cloud/Second+Page"},
        )
        self.assertEqual(item["captions"], ["https://kb.solo.cloud/captions.vtt"])
        self.assertTrue(item["binary_downloaded"])
        self.assertEqual(item["local_path"], "videos/media/tutorial.mp4")
        self.assertEqual(item["sha256"], "abc")

    def test_distinct_video_urls_remain_distinct(self):
        result = deduplicate_video_entities([
            {"page_url": "https://kb.solo.cloud/A", "video_url": "https://cdn.example/a.mp4", "title": "A"},
            {"page_url": "https://kb.solo.cloud/B", "video_url": "https://cdn.example/b.mp4", "title": "B"},
        ])
        self.assertEqual(len(result), 2)


    def test_generic_video_filename_uses_meaningful_source_page_title(self):
        result = deduplicate_video_entities([
            {
                "page_url": "https://kb.solo.cloud/5.9+Well+Planning",
                "page_title": "ROGII | Help Resources",
                "video_url": "https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/video.mp4",
                "title": "Video",
            },
            {
                "page_url": "https://kb.solo.cloud/5.5+Image+Log+Interpretation",
                "page_title": "ROGII | Help Resources",
                "video_url": "https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009320011/Video.mp4",
                "title": "ROGII | Help Resources",
            },
        ])
        self.assertEqual(
            [item["title"] for item in result],
            ["Well Planning video", "Image Log Interpretation video"],
        )

    def test_duplicate_url_fragments_merge_without_losing_download_metadata(self):
        result = deduplicate_video_entities([
            {
                "page_url": "https://kb.solo.cloud/Page+A",
                "video_url": "https://cdn.example/lesson.mp4#t=0",
                "title": "Lesson",
            },
            {
                "page_url": "https://kb.solo.cloud/Page+B",
                "video_url": "https://cdn.example/lesson.mp4#t=30",
                "title": "Lesson",
                "binary_downloaded": True,
                "local_path": "videos/media/lesson.mp4",
                "bytes": 123,
            },
        ])
        self.assertEqual(len(result), 1)
        self.assertEqual(
            set(result[0]["source_pages"]),
            {"https://kb.solo.cloud/Page+A", "https://kb.solo.cloud/Page+B"},
        )
        self.assertTrue(result[0]["binary_downloaded"])
        self.assertEqual(result[0]["local_path"], "videos/media/lesson.mp4")


if __name__ == "__main__":
    unittest.main()
