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


if __name__ == "__main__":
    unittest.main()
