from enum import Enum
from htmlnode import LeafNode


class TextType(Enum):
  TEXT = "text"
  BOLD = "bold"
  ITALIC = "italic"
  CODE = "code"
  LINK = "link"
  IMAGE = "image"

class TextNode():
  def __init__(self, text, text_type, url: str | None = None):
    self.text = text
    self.text_type = TextType(text_type)
    self.url = url

  def __eq__(self, other):
    if not isinstance(other, TextNode):
        return NotImplemented
    
    return (
        self.text == other.text
        and self.text_type == other.text_type
        and self.url == other.url
    )

  def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"
  

def text_to_textnodes(text: str) -> list[TextNode]:
    from split_nodes import (
        split_nodes_delimiter,
        split_nodes_image,
        split_nodes_link,
    )

    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)
    if text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    if text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    if text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    if text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, {"href": text_node.url})
    if text_node.text_type == TextType.IMAGE:
        return LeafNode(
            "img", "", {"src": text_node.url, "alt": text_node.text}
        )
    raise ValueError(f"Unsupported text type: {text_node.text_type}")