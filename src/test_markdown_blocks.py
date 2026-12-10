import unittest

from markdown_blocks import BlockType, block_to_block_type, markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
    def test_splits_markdown_into_blocks(self):
        markdown = (
            "# This is a heading\n\n"
            "This is a paragraph of text. It has some **bold** and _italic_ "
            "words inside of it.\n\n"
            "- This is the first list item in a list block\n"
            "- This is a list item\n"
            "- This is another list item"
        )
        self.assertEqual(
            markdown_to_blocks(markdown),
            [
                "# This is a heading",
                "This is a paragraph of text. It has some **bold** and _italic_ "
                "words inside of it.",
                "- This is the first list item in a list block\n"
                "- This is a list item\n"
                "- This is another list item",
            ],
        )

    def test_strips_block_whitespace_and_skips_empty_blocks(self):
        self.assertEqual(
            markdown_to_blocks("\n\n  # Heading  \n\n\n  Paragraph \n\n\n"),
            ["# Heading", "Paragraph"],
        )

    def test_empty_markdown_returns_empty_list(self):
        self.assertEqual(markdown_to_blocks(" \n\n  \n\n"), [])


class TestBlockToBlockType(unittest.TestCase):
    def test_classifies_heading_levels(self):
        for heading in (
            "# Heading",
            "## Heading",
            "### Heading",
            "#### Heading",
            "##### Heading",
            "###### Heading",
        ):
            with self.subTest(heading=heading):
                self.assertEqual(block_to_block_type(heading), BlockType.HEADING)

    def test_rejects_invalid_headings(self):
        self.assertEqual(
            block_to_block_type("####### Too many"),
            BlockType.PARAGRAPH,
        )
        self.assertEqual(block_to_block_type("#No space"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("# "), BlockType.PARAGRAPH)

    def test_classifies_multiline_code_block(self):
        self.assertEqual(
            block_to_block_type("```\nprint('hello')\n```"),
            BlockType.CODE,
        )

    def test_rejects_incomplete_code_block(self):
        self.assertEqual(
            block_to_block_type("```\nprint('hello')"),
            BlockType.PARAGRAPH,
        )
        self.assertEqual(
            block_to_block_type("```print('hello')```"),
            BlockType.PARAGRAPH,
        )

    def test_classifies_quotes_with_or_without_space(self):
        self.assertEqual(
            block_to_block_type("> quote\n>another line"),
            BlockType.QUOTE,
        )

    def test_rejects_quote_block_with_unquoted_line(self):
        self.assertEqual(
            block_to_block_type("> quote\nnot quoted"),
            BlockType.PARAGRAPH,
        )

    def test_classifies_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- first\n- second"),
            BlockType.UNORDERED_LIST,
        )

    def test_rejects_unordered_list_without_space_or_consistency(self):
        self.assertEqual(block_to_block_type("-no space"), BlockType.PARAGRAPH)
        self.assertEqual(
            block_to_block_type("- first\n* second"),
            BlockType.PARAGRAPH,
        )

    def test_classifies_sequential_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. first\n2. second\n3. third"),
            BlockType.ORDERED_LIST,
        )

    def test_rejects_nonsequential_ordered_list(self):
        for block in ("2. starts wrong", "1. first\n3. skipped"):
            with self.subTest(block=block):
                self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_classifies_other_text_as_paragraph(self):
        self.assertEqual(
            block_to_block_type("Ordinary paragraph text"),
            BlockType.PARAGRAPH,
        )


if __name__ == "__main__":
    unittest.main()
