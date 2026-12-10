import tempfile
import unittest
from pathlib import Path

from main import extract_title, generate_page, generate_pages_recursive


class TestExtractTitle(unittest.TestCase):
    def test_extracts_and_strips_h1_title(self):
        self.assertEqual("Hello", extract_title("# Hello "))

    def test_skips_other_heading_levels(self):
        self.assertEqual(
            "Page title", extract_title("## Section\n# Page title\n### Detail")
        )

    def test_raises_when_h1_is_missing(self):
        with self.assertRaises(ValueError):
            extract_title("## Not a page title")


class TestGeneratePage(unittest.TestCase):
    def test_generates_page_and_creates_destination_directory(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            markdown_path = root / "index.md"
            template_path = root / "template.html"
            destination_path = root / "nested" / "index.html"
            markdown_path.write_text("# Hello\n\nA paragraph.", encoding="utf-8")
            template_path.write_text(
                "<title>{{ Title }}</title><main>{{ Content }}</main>",
                encoding="utf-8",
            )

            generate_page(
                str(markdown_path),
                str(template_path),
                str(destination_path),
            )

            self.assertEqual(
                "<title>Hello</title>"
                "<main><div><h1>Hello</h1><p>A paragraph.</p></div></main>",
                destination_path.read_text(encoding="utf-8"),
            )


class TestGeneratePagesRecursive(unittest.TestCase):
    def test_generates_markdown_pages_in_matching_directory_structure(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            content_directory = root / "content"
            nested_directory = content_directory / "blog" / "post"
            nested_directory.mkdir(parents=True)
            (content_directory / "index.md").write_text(
                "# Home", encoding="utf-8"
            )
            (nested_directory / "index.md").write_text(
                "# Post", encoding="utf-8"
            )
            (nested_directory / "notes.txt").write_text(
                "Not a Markdown page", encoding="utf-8"
            )
            template_path = root / "template.html"
            template_path.write_text(
                "<title>{{ Title }}</title>", encoding="utf-8"
            )
            destination_directory = root / "public"

            generate_pages_recursive(
                str(content_directory),
                str(template_path),
                str(destination_directory),
            )

            self.assertEqual(
                "<title>Home</title>",
                (destination_directory / "index.html").read_text(
                    encoding="utf-8"
                ),
            )
            self.assertEqual(
                "<title>Post</title>",
                (
                    destination_directory / "blog" / "post" / "index.html"
                ).read_text(encoding="utf-8"),
            )
            self.assertFalse(
                (destination_directory / "blog" / "post" / "notes.html").exists()
            )


if __name__ == "__main__":
    unittest.main()
