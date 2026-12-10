import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    return [
        block.strip()
        for block in markdown.split("\n\n")
        if block.strip()
    ]


def block_to_block_type(block: str) -> BlockType:
    if re.match(r"^#{1,6} .+", block):
        return BlockType.HEADING

    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    lines = block.split("\n")

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    expected_number = 1
    for line in lines:
        match = re.match(r"^([0-9]+)\. ", line)
        if match is None or int(match.group(1)) != expected_number:
            break
        expected_number += 1
    else:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
