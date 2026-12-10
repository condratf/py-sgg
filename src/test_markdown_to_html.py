import unittest

from markdown_to_html import markdown_to_html_node


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        markdown = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        self.assertEqual(
            markdown_to_html_node(markdown).to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>",
        )

    def test_codeblock_preserves_inline_markdown_and_newlines(self):
        markdown = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        self.assertEqual(
            markdown_to_html_node(markdown).to_html(),
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings_use_their_markdown_level(self):
        self.assertEqual(
            markdown_to_html_node("# Heading\n\n### **Bold** heading").to_html(),
            "<div><h1>Heading</h1><h3><b>Bold</b> heading</h3></div>",
        )

    def test_quote_and_lists_create_nested_blocks(self):
        markdown = (
            "> A quote\n> with two lines\n\n"
            "- **first** item\n- second item\n\n"
            "1. first ordered item\n2. _second_ ordered item"
        )
        self.assertEqual(
            markdown_to_html_node(markdown).to_html(),
            "<div><blockquote>A quote with two lines</blockquote>"
            "<ul><li><b>first</b> item</li><li>second item</li></ul>"
            "<ol><li>first ordered item</li><li><i>second</i> "
            "ordered item</li></ol></div>",
        )

    def test_empty_markdown_returns_empty_div(self):
        self.assertEqual(markdown_to_html_node("").to_html(), "<div></div>")


if __name__ == "__main__":
    unittest.main()
