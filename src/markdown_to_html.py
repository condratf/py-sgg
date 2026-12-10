from htmlnode import HTMLNode, LeafNode, ParentNode
from markdown_blocks import BlockType, block_to_block_type, markdown_to_blocks
from textnode import (
    TextNode,
    TextType,
    text_node_to_html_node,
    text_to_textnodes,
)


def text_to_children(text: str) -> list[HTMLNode]:
    children: list[HTMLNode] = []
    for text_node in text_to_textnodes(text):
        children.append(text_node_to_html_node(text_node))
    if not children:
        children.append(LeafNode(None, ""))
    return children


def block_to_html_node(block: str) -> HTMLNode:
    block_type = block_to_block_type(block)

    if block_type == BlockType.HEADING:
        level = len(block) - len(block.lstrip("#"))
        tag = f"h{level}"
        content = block[level + 1 :]
        return ParentNode(tag, text_to_children(content))

    if block_type == BlockType.CODE:
        code = TextNode(block[4:-3], TextType.CODE)
        code_node = text_node_to_html_node(code)
        return ParentNode("pre", [code_node])

    if block_type == BlockType.QUOTE:
        content = " ".join(line[1:].lstrip() for line in block.split("\n"))
        return ParentNode("blockquote", text_to_children(content))

    if block_type == BlockType.UNORDERED_LIST:
        items = [
            ParentNode("li", text_to_children(line[2:]))
            for line in block.split("\n")
        ]
        return ParentNode("ul", items)

    if block_type == BlockType.ORDERED_LIST:
        items: list[HTMLNode] = []
        for line in block.split("\n"):
            _, item = line.split(". ", 1)
            items.append(ParentNode("li", text_to_children(item)))
        return ParentNode("ol", items)

    content = block.replace("\n", " ")
    return ParentNode("p", text_to_children(content))


def markdown_to_html_node(markdown: str) -> ParentNode:
    block_nodes = [
        block_to_html_node(block)
        for block in markdown_to_blocks(markdown)
    ]
    return ParentNode("div", block_nodes or [LeafNode(None, "")])
