import unittest
from bs4 import BeautifulSoup
from archive_entities import extract_video_entities


class VideoEntityExtractionTests(unittest.TestCase):
    def test_html5_video_and_caption_track(self):
        soup = BeautifulSoup("""
        <html><head><title>Landing workflow</title></head><body>
          <video poster="/media/landing.png" title="Landing example">
            <source src="/media/landing.mp4" type="video/mp4">
            <track kind="captions" src="/media/landing-en.vtt" srclang="en">
          </video>
        </body></html>
        """, "html.parser")
        items = extract_video_entities(soup, "https://kb.solo.cloud/lesson", "Landing workflow")
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["video_url"], "https://kb.solo.cloud/media/landing.mp4")
        self.assertEqual(items[0]["poster_url"], "https://kb.solo.cloud/media/landing.png")
        self.assertEqual(items[0]["captions"], ["https://kb.solo.cloud/media/landing-en.vtt"])
        self.assertFalse(items[0]["binary_downloaded"])

    def test_embedded_player_and_jsonld(self):
        soup = BeautifulSoup("""
        <html><head>
          <script type="application/ld+json">
          {"@context":"https://schema.org","@type":"VideoObject",
           "name":"Geosteering tutorial","description":"A tutorial",
           "embedUrl":"https://player.vimeo.com/video/123",
           "thumbnailUrl":"https://cdn.example/thumb.jpg"}
          </script>
        </head><body>
          <iframe src="https://player.vimeo.com/video/123" title="Geosteering tutorial"></iframe>
        </body></html>
        """, "html.parser")
        items = extract_video_entities(soup, "https://kb.solo.cloud/webinar", "Webinar")
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["title"], "Geosteering tutorial")
        self.assertEqual(items[0]["description"], "A tutorial")
        self.assertEqual(items[0]["source_type"], "schema.org/VideoObject")

    def test_generic_page_title_is_replaced_by_video_filename(self):
        soup = BeautifulSoup("""
        <html><head><title>ROGII | Help Resources</title></head><body>
          <video><source src="https://rogii-portal-prod.s3.amazonaws.com/tutorials/Well_Correlation_Mode.mp4"></video>
        </body></html>
        """, "html.parser")
        items = extract_video_entities(soup, "https://kb.solo.cloud/page", "ROGII | Help Resources")
        self.assertEqual(items[0]["title"], "Well Correlation Mode")

    def test_video_link_and_transcript(self):
        soup = BeautifulSoup("""
        <html><body>
          <a href="https://cdn.example/clip.mp4">Watch clip</a>
          <a href="/docs/transcript.vtt">Transcript</a>
        </body></html>
        """, "html.parser")
        items = extract_video_entities(soup, "https://kb.solo.cloud/page", "Page")
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["title"], "Watch clip")
        self.assertEqual(items[0]["captions"], ["https://kb.solo.cloud/docs/transcript.vtt"])


if __name__ == "__main__":
    unittest.main()
