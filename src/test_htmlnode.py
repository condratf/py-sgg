import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            props={"href": "https://www.google.com", "target": "_blank"}
        )
        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_to_html_with_no_props(self):
        self.assertEqual(HTMLNode().props_to_html(), "")

    def test_props_to_html_with_empty_props(self):
        self.assertEqual(HTMLNode(props={}).props_to_html(), "")

    def test_to_html_is_not_implemented(self):
        with self.assertRaises(NotImplementedError):
            HTMLNode().to_html()

    def test_repr_includes_node_data(self):
        node = HTMLNode("a", "Boot.dev", [], {"href": "https://boot.dev"})
        self.assertEqual(
            repr(node),
            "HTMLNode(tag='a', value='Boot.dev', children=[], "
            "props={'href': 'https://boot.dev'})",
        )


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_other_tag(self):
        node = LeafNode("strong", "Important")
        self.assertEqual(node.to_html(), "<strong>Important</strong>")

    def test_leaf_to_html_with_props(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_without_tag_returns_raw_text(self):
        node = LeafNode(None, "Plain text")
        self.assertEqual(node.to_html(), "Plain text")

    def test_leaf_without_value_raises_value_error(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_does_not_accept_children(self):
        with self.assertRaises(TypeError):
            LeafNode("p", "Hello", children=[])  # type: ignore

    def test_repr_excludes_children(self):
        node = LeafNode("p", "Hello", {"class": "intro"})
        self.assertEqual(
            repr(node),
            "LeafNode(tag='p', value='Hello', props={'class': 'intro'})",
        )

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_props(self):
        child_node = LeafNode("span", "content")
        parent_node = ParentNode(
            "div",
            [child_node],
            props={"class": "container", "id": "main"},
        )
        self.assertEqual(
            parent_node.to_html(),
            '<div class="container" id="main"><span>content</span></div>',
        )

    def test_to_html_multiple_children(self):
        parent_node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
            ],
        )
        self.assertEqual(
            parent_node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i></p>",
        )

    def test_to_html_deeply_nested_parents(self):
        deep_leaf = LeafNode("code", "x = 1")
        inner_parent = ParentNode("pre", [deep_leaf], props={"class": "code-block"})
        outer_parent = ParentNode("section", [inner_parent])
        self.assertEqual(
            outer_parent.to_html(),
            '<section><pre class="code-block"><code>x = 1</code></pre></section>',
        )

    def test_to_html_raises_when_tag_is_none(self):
        parent_node = ParentNode(None, [LeafNode("span", "child")])  # type: ignore
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_raises_when_children_is_none(self):
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_raises_when_children_is_empty_list(self):
        parent_node = ParentNode("div", [])
        with self.assertRaises(ValueError):
            parent_node.to_html()


if __name__ == "__main__":
    unittest.main()
