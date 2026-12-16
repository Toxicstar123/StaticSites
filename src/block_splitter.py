from enum import Enum

class BlockType(Enum):
    PARA = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered list"
    OLIST = "ordered list"

def markdown_to_blocks(md_text: str) -> list[str]:
    md_blocks: list[str] = md_text.split("\n\n")
    split_blocks = []
    for block in md_blocks:
        stripped_block = block.strip()
        if stripped_block:
            split_blocks.append(stripped_block)
    return split_blocks

def block_to_block_type(block: str) -> BlockType:
    # Headings
    if block.startswith("#"):
        # Check that 1-6 #
        if len(block) > 6:
            if not block[6:].startswith("#"):
                return BlockType.HEADING
        elif not block.endswith("#"):
            return BlockType.HEADING
    # Code
    elif block.startswith("```") and block.endswith("```"):
        return BlockType.CODE
    # Quotes
    elif block.startswith(">"):
        lines = block.split("\n")
        quote = True
        for line in lines:
            if not line.startswith(">"):
                quote = False
        if quote:
            return BlockType.QUOTE
    # Unordered List
    elif block.startswith("- "):
        lines = block.split("\n")
        ulist = True
        for line in lines:
            if not line.startswith("- "):
                ulist = False
        if ulist:
            return BlockType.ULIST
    # Ordered list
    elif block.startswith("1. "):
        lines = block.split("\n")
        olist = True
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                olist = False
            i += 1
        if olist:
            return BlockType.OLIST
    # Paragraph if none are valid
    return BlockType.PARA