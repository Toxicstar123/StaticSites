from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import TextNode, TextType, text_node_to_html_node
from block_splitter import markdown_to_blocks, block_to_block_type, BlockType
from parser import text_to_textnodes

def markdown_to_html_node(md: str) -> HTMLNode:
    blocks = markdown_to_blocks(md)
    # All the nested blocks will be children of this file node
    file = ParentNode(tag="div", children=None)
    # Iterate over the blocks to find their block type
    for block in blocks:
        block_type = block_to_block_type(block)
        # Transform the block into a parent HTMLNode
        block_node = block_to_html(block, block_type)
        # and assign its content as children to it
        if not file.children:
            file.children = [block_node]
        else:
            file.children.append(block_node)
    return file

def block_to_html(block: str, type: BlockType) -> ParentNode:
    match type:
        case BlockType.PARA:
            new_block = block.replace("\n", " ")
            return ParentNode("p", block_text_to_html(new_block))
        
        case BlockType.HEADING:
            if len(block) > 6:
                sharps = block[0:6].count("#")
            else:
                sharps = block[0:len(block)].count("#")
            new_block = block.lstrip("#").lstrip(" ")
            return ParentNode(f"h{sharps}", block_text_to_html(new_block))
        
        case BlockType.CODE:
            new_block = block.strip("`").lstrip("\n")
            return ParentNode("pre", [text_node_to_html_node(TextNode(new_block, TextType.CODE))])
        
        case BlockType.ULIST:
            list_items = []
            lines = block.split("\n")
            for line in lines:
                cut_line = line[2:]
                list_items.append(ParentNode("li", block_text_to_html(cut_line)))
            return ParentNode("ul", list_items)
        
        case BlockType.OLIST:
            list_items = []
            lines = block.split("\n")
            for line in lines:
                cut_line = line[3:]
                list_items.append(ParentNode("li", block_text_to_html(cut_line)))
            return ParentNode("ol", list_items)
        
        case BlockType.QUOTE:
            striped_lines = ""
            lines = block.split("\n")
            for line in lines:
                striped_lines += f"{line.lstrip(">").lstrip(" ")} "
            striped_lines = striped_lines.rstrip(" ")
            return ParentNode("blockquote", block_text_to_html(striped_lines))
        
        case _:
            raise Exception("Unrecognised BlockType")

def block_text_to_html(block: str) -> list[LeafNode]:
    split_block_text = text_to_textnodes(block)
    html_nodes = []
    for node in split_block_text:
        html_nodes.append(text_node_to_html_node(node))
    return html_nodes