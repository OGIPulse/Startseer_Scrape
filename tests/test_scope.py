import unittest
from bs4 import BeautifulSoup

import crawler


class StarSteerScopeTests(unittest.TestCase):
    def setUp(self):
        self.html = """
        <html><head><title>StarSteer Manual</title></head><body>
          <header><a href="/Projects">Projects</a></header>
          <nav class="global-nav">
            <a href="/Solo+Status">Solo Status</a>
            <a href="/Data+Sources">Data Sources</a>
          </nav>
          <main id="application-shell">
            <div class="page-content">
              <h1>StarSteer Manual</h1>
              <p>This is a representative StarSteer documentation page with enough
              descriptive text to represent a real article body. It contains
              useful procedures, explanations, and chapter navigation links.</p>
              <h2>Introduction</h2>
              <p>Use the object tree and ribbon to configure the project and review
              the well data. The following chapter links are part of the manual.</p>
              <a href="/1.+StarSteer+Introduction">StarSteer Introduction</a>
              <a href="/4.+Typewell+Referencing">Typewell Referencing</a>
            </div>
            <div class="sidebar">
              <a href="/Well+Streaming">Well Streaming</a>
            </div>
          </main>
          <footer><a href="/Solo+Feed">Solo Feed</a></footer>
        </body></html>
        """
        self.soup = BeautifulSoup(self.html, "html.parser")

    def test_selects_article_body_not_site_shell(self):
        root, anchors, audit = crawler.documentation_anchors(self.soup)
        self.assertIsNotNone(root)
        self.assertIn("page-content", root.get("class", []))
        hrefs = {a.get("href") for a in anchors}
        self.assertIn("/1.+StarSteer+Introduction", hrefs)
        self.assertIn("/4.+Typewell+Referencing", hrefs)
        self.assertNotIn("/Projects", hrefs)
        self.assertNotIn("/Solo+Status", hrefs)
        self.assertNotIn("/Well+Streaming", hrefs)
        self.assertIsNotNone(audit["selected"])

    def test_global_navigation_is_excluded(self):
        nav_link = self.soup.select_one(".global-nav a")
        sidebar_link = self.soup.select_one(".sidebar a")
        self.assertTrue(crawler.is_global_navigation_node(nav_link))
        self.assertTrue(crawler.is_global_navigation_node(sidebar_link))

    def test_seed_urls_preserve_canonical_case(self):
        self.assertIn("/Best+Geosteering+Practices", crawler.STARSTEER_ROOT_PATHS)
        self.assertIn("/StarSteer+Manual", crawler.STARSTEER_ROOT_PATHS)
        self.assertNotIn("/best+geosteering+practices", crawler.STARSTEER_ROOT_PATHS)

    def test_flat_chapter_urls_are_allowed_but_solo_home_pages_are_not(self):
        self.assertTrue(crawler.in_starsteer_tree("https://kb.solo.cloud/1.+StarSteer+Introduction"))
        self.assertTrue(crawler.in_starsteer_tree("https://kb.solo.cloud/4.+Typewell+Referencing"))
        self.assertFalse(crawler.in_starsteer_tree("https://kb.solo.cloud/"))
        self.assertFalse(crawler.in_starsteer_tree("https://kb.solo.cloud/Projects"))
        self.assertFalse(crawler.in_starsteer_tree("https://example.com/1.+StarSteer+Introduction"))

    def test_navigation_only_page_has_no_article_root(self):
        soup = BeautifulSoup(
            '<html><body><nav><a href="/Projects">Projects</a></nav>'
            '<div class="sidebar"><a href="/Solo+Feed">Solo Feed</a></div>'
            '</body></html>',
            "html.parser",
        )
        root, anchors, audit = crawler.documentation_anchors(soup)
        self.assertIsNone(root)
        self.assertEqual(anchors, [])
        self.assertIsNone(audit["selected"])

    def test_starsteer_tree_navigation_links_are_discovered(self):
        soup = BeautifulSoup('''<html><body><aside class="sidebar"><ul>
          <li><a href="/StarSteer+Manual">Manual</a></li>
          <li><a href="/Chapter+One">Chapter One</a></li>
        </ul></aside></body></html>''', "html.parser")
        hrefs = {a.get("href") for a in crawler.navigation_tree_anchors(soup)}
        self.assertIn("/StarSteer+Manual", hrefs)
        self.assertIn("/Chapter+One", hrefs)

    def test_all_user_supplied_roots_are_present(self):
        expected = {
            "/StarSteer", "/StarSteer+Quick+Start+Guide", "/StarSteer+Manual",
            "/Best+Geosteering+Practices", "/Webinar+Recordings",
            "/Additional+Modules", "/Python+Script+Database", "/Limitations",
        }
        self.assertEqual(crawler.STARSTEER_ROOT_PATHS, expected)


    def test_video_extensions_and_stream_manifests_are_skipped(self):
        self.assertEqual(crawler.classify_asset("https://cdn.example/lesson.mp4"), "video_skipped")
        self.assertEqual(crawler.classify_asset("https://cdn.example/lesson.webm"), "video_skipped")
        self.assertEqual(crawler.classify_asset("https://cdn.example/master.m3u8"), "video_skipped")
        self.assertEqual(crawler.classify_asset("https://cdn.example/chunk.ts"), "video_skipped")
        self.assertEqual(crawler.classify_asset("https://cdn.example/segment", "video/mp2t"), "video_skipped")
        self.assertEqual(crawler.classify_asset("https://cdn.example/stream", "application/dash+xml"), "video_skipped")

    def test_non_video_help_resources_are_classified(self):
        self.assertEqual(crawler.classify_asset("https://kb.solo.cloud/manual.pdf"), "attachments")
        self.assertEqual(crawler.classify_asset("https://kb.solo.cloud/inline-file", "application/pdf"), "attachments")
        self.assertEqual(crawler.classify_asset("https://cdn.example/figure.png"), "images")
        self.assertEqual(crawler.classify_asset("https://cdn.example/theme.css"), "web_resources")
        self.assertEqual(crawler.classify_asset("https://cdn.example/app.js"), "web_resources")
        self.assertEqual(crawler.classify_asset("https://cdn.example/font.woff2"), "web_resources")
        self.assertEqual(crawler.classify_asset("https://cdn.example/narration.mp3"), "audio")

    def test_extensionless_attachment_uses_headers_or_download_attribute(self):
        self.assertEqual(
            crawler.classify_asset("https://kb.solo.cloud/download/123", "application/pdf", 'attachment; filename="manual.pdf"'),
            "attachments",
        )
        self.assertEqual(
            crawler.classify_asset("https://kb.solo.cloud/resource/123", download_attr=True),
            "attachments",
        )

    def test_video_is_never_classified_as_an_attachment(self):
        self.assertEqual(
            crawler.classify_asset("https://kb.solo.cloud/download/123", "video/mp4", 'attachment; filename="lesson.mp4"'),
            "video_skipped",
        )



    def test_css_dependencies_include_urls_and_imports(self):
        refs = crawler.extract_css_urls(
            "body{background:url('../images/map.png')} "
            "@import url('layout.css'); @import 'print.css'; "
            "@font-face{src:url(fonts/ui.woff2)}"
        )
        self.assertEqual(
            refs,
            ["../images/map.png", "layout.css", "print.css", "fonts/ui.woff2"],
        )



    def test_html_login_pages_are_not_misclassified_as_assets(self):
        self.assertIsNone(
            crawler.classify_asset("https://cdn.example/manual.pdf", "text/html")
        )
        self.assertIsNone(
            crawler.classify_asset("https://cdn.example/app.js", "text/html", resource_type="script")
        )



if __name__ == "__main__":
    unittest.main()
