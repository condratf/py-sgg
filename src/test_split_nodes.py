import unittest

from split_nodes import split_nodes_delimiter, split_nodes_image, split_nodes_link
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_splits_text_around_delimited_section(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_preserves_nodes_that_are_not_plain_text(self):
        node = TextNode("already bold", TextType.BOLD)
        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [node],
        )

    def test_ignores_empty_segments(self):
        node = TextNode("`code`", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [TextNode("code", TextType.CODE)],
        )

    def test_raises_for_unmatched_delimiter(self):
        node = TextNode("text with `unclosed code", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "`", TextType.CODE)


class TestSplitNodesImage(unittest.TestCase):
    def test_splits_text_around_images(self):
        node = TextNode(
            "before ![first](https://example.com/first.png) "
            "and ![second](https://example.com/second.png) after",
            TextType.TEXT,
        )
        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("before ", TextType.TEXT),
                TextNode("first", TextType.IMAGE, "https://example.com/first.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("second", TextType.IMAGE, "https://example.com/second.png"),
                TextNode(" after", TextType.TEXT),
            ],
        )

    def test_preserves_nodes_without_images(self):
        plain = TextNode("plain text", TextType.TEXT)
        bold = TextNode("bold text", TextType.BOLD)
        self.assertEqual(split_nodes_image([plain, bold]), [plain, bold])


class TestSplitNodesLink(unittest.TestCase):
    def test_splits_text_around_links(self):
        node = TextNode(
            "This is text with a link "
            "[to boot dev](https://www.boot.dev) and "
            "[to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube",
                    TextType.LINK,
                    "https://www.youtube.com/@bootdotdev",
                ),
            ],
        )

    def test_does_not_treat_images_as_links(self):
        node = TextNode(
            "![image](https://example.com/image.png)", TextType.TEXT
        )
        self.assertEqual(split_nodes_link([node]), [node])

    def test_preserves_existing_non_text_nodes(self):
        node = TextNode("already linked", TextType.LINK, "https://example.com")
        self.assertEqual(split_nodes_link([node]), [node])


if __name__ == "__main__":
    unittest.main()
