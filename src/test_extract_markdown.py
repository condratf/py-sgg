import unittest

from split_nodes import extract_markdown_images, extract_markdown_links


class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")], matches
        )

    def test_extracts_multiple_images_in_order(self):
        matches = extract_markdown_images(
            "![rick roll](https://example.com/rick.gif) "
            "![obi wan](https://example.com/obi.jpeg)"
        )
        self.assertEqual(
            [
                ("rick roll", "https://example.com/rick.gif"),
                ("obi wan", "https://example.com/obi.jpeg"),
            ],
            matches,
        )

    def test_image_extraction_returns_empty_list_when_no_images(self):
        self.assertEqual([], extract_markdown_images("No images here"))
        self.assertEqual(
            [],
            extract_markdown_images("[a link](https://example.com)"),
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link "
            "[to boot dev](https://www.boot.dev) and "
            "[to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            matches,
        )

    def test_link_extraction_ignores_images(self):
        matches = extract_markdown_links(
            "![an image](https://example.com/image.png) "
            "[a link](https://example.com)"
        )
        self.assertEqual([("a link", "https://example.com")], matches)

    def test_link_extraction_returns_empty_list_when_no_links(self):
        self.assertEqual(
            [],
            extract_markdown_links(
                "No links here or ![an image](https://example.com/image.png)"
            ),
        )


if __name__ == "__main__":
    unittest.main()
