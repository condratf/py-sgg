import re

from textnode import TextNode, TextType


MARKDOWN_IMAGE_PATTERN = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")
MARKDOWN_LINK_PATTERN = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]*)\)")


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return MARKDOWN_IMAGE_PATTERN.findall(text)


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return MARKDOWN_LINK_PATTERN.findall(text)


def _split_nodes(
    old_nodes: list[TextNode], pattern: re.Pattern[str], text_type: TextType
) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        matches = list(pattern.finditer(node.text))
        if not matches:
            new_nodes.append(node)
            continue

        cursor = 0
        for match in matches:
            if cursor < match.start():
                new_nodes.append(
                    TextNode(node.text[cursor:match.start()], TextType.TEXT)
                )
            new_nodes.append(TextNode(match.group(1), text_type, match.group(2)))
            cursor = match.end()

        if cursor < len(node.text):
            new_nodes.append(TextNode(node.text[cursor:], TextType.TEXT))

    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes(old_nodes, MARKDOWN_IMAGE_PATTERN, TextType.IMAGE)


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes(old_nodes, MARKDOWN_LINK_PATTERN, TextType.LINK)


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    if not delimiter:
        raise ValueError("Delimiter cannot be empty")

    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(f"Unmatched delimiter: {delimiter}")

        for index, part in enumerate(parts):
            if part:
                part_type = text_type if index % 2 else TextType.TEXT
                new_nodes.append(TextNode(part, part_type))

    return new_nodes