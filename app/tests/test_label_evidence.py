import unittest
from unittest.mock import patch

from app.backend import analyze, barcode_lookup as lookup


class LabelEvidenceTests(unittest.TestCase):
    def test_missing_source_requests_packaging(self):
        with patch.object(lookup, "search_web", return_value=[]), patch.object(analyze, "analyze") as ai:
            self.assertEqual(lookup.analyze_barcode({"name": "测试饮料"}), {"needsLabel": True})
            ai.assert_not_called()

    def test_review_only_returns_verbatim_text_from_the_cited_result(self):
        url = "https://example.org/product"
        items = [{"title": "测试饮料", "url": url, "snippet": "测试饮料 配料表：水、茶叶。"}]
        with patch.object(lookup, "search_web", return_value=items), patch.object(analyze, "API_KEY", "test"), patch.object(analyze, "analyze") as ai:
            for excerpt, source, expected in [
                ("水、茶叶", url, {"candidate": "水、茶叶", "url": url}),
                ("水", url, {"needsLabel": True}),
                ("水、茶叶", url + "2", {"needsLabel": True}),
                ("水、牛奶", url, {"needsLabel": True}),
            ]:
                with self.subTest(excerpt=excerpt, source=source), patch.object(analyze, "_call_llm"), patch.object(
                    analyze, "_parse_json", return_value={"found": True, "text": excerpt, "url": source}
                ):
                    self.assertEqual(lookup.analyze_barcode({"name": "测试饮料", "review": True}), expected)
            ai.assert_not_called()
