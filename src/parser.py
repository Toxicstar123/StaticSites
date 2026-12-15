import re
from textnode import TextNode, TextType

delim_type: dict = {"`": TextType.CODE,
                    "**": TextType.BOLD,
                    "_": TextType.ITALIC}

def text_to_textnodes(text: str) -> list[TextNode]:
    node = TextNode(text, TextType.PLAIN)
    return split_nodes_delimiter(split_nodes_image(split_nodes_link([node])))

def split_nodes_delimiter(old_nodes: list[TextNode]) -> list[TextNode]:
    nodes = old_nodes
    changed: bool = True

    # Check validity
    for node in old_nodes:
        if node.text.count("`") % 2 or node.text.count("**") % 2 or node.text.count("_") % 2:
            raise Exception("Invalid markdown syntax, uneven number of delimiters")

    while changed:
        new_nodes: list[TextNode] = []
        changed = False

        for node in nodes:
            if "`" not in node.text and "**" not in node.text and "_" not in node.text:
                new_nodes.append(node)
            else:
                changed = True
                delim = delim_finder(node)
                new_nodes.extend(spliter(node, delim, delim_type[delim]))
            nodes = new_nodes

    return new_nodes

def split_nodes_image(old_node: list[TextNode]) -> list[TextNode]:
    # Gather images
    new_nodes: list[TextNode] = []
    for node in old_node:
        images = extract_markdown_images(node.text)
        # Split the node using its images
        temp: list[TextNode] = [node]
        changed = True
        while changed:
            changed = False
            for img in images:
                temper: list[TextNode] = []
                for tnode in temp:
                    if f"![{img[0]}]({img[1]})" in tnode.text:
                        res = tnode.text.split(f"![{img[0]}]({img[1]})", 1)
                        changed = True
                        if res[0]:
                            temper.append(TextNode(res[0], TextType.PLAIN))
                        temper.append(TextNode(img[0], TextType.IMAGE, img[1]))
                        if res[1]:
                            temper.append(TextNode(res[1], TextType.PLAIN))
                    else:
                        temper.append(tnode)
                temp = temper.copy()
        new_nodes.extend(temp)
    return new_nodes


def split_nodes_link(old_node: list[TextNode]) -> list[TextNode]:
    # Gather links
    new_nodes: list[TextNode] = []
    for node in old_node:
        links = extract_markdown_links(node.text)
        # Split the node using its links
        temp: list[TextNode] = [node]
        changed = True
        while changed:
            changed = False
            for link in links:
                temper: list[TextNode] = []
                for tnode in temp:
                    if f"[{link[0]}]({link[1]})" in tnode.text:
                        res = tnode.text.split(f"[{link[0]}]({link[1]})", 1)
                        changed = True
                        if res[0]:
                            temper.append(TextNode(res[0], TextType.PLAIN))
                        temper.append(TextNode(link[0], TextType.LINK, link[1]))
                        if res[1]:
                            temper.append(TextNode(res[1], TextType.PLAIN))
                    else:
                        temper.append(tnode)
                temp = temper.copy()
        new_nodes.extend(temp)
    return new_nodes

def spliter(node: TextNode, delimiter: str, text_type: TextType) -> list[TextNode]:
    output_nodes = []
    res = node.text.split(delimiter, maxsplit=2)
    if node.text[0] != delimiter[0]:
        output_nodes.append(TextNode(res[0], node.tex_type))
    output_nodes.append(TextNode(res[1], text_type))
    if node.text[-1] != delimiter[0]:
        output_nodes.append(TextNode(res[2], node.tex_type))
    return output_nodes

def delim_finder(node: TextNode) -> str:
    temp = node.text
    while temp[0] not in "`*_":
        temp = temp[1:]
    if temp[0] == "*":
        return "**"
    return temp[0]

def extract_markdown_images(text: str) -> list[tuple]:
    imgs = []
    matches = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    for match in matches:
        imgs.append((match[0], match[1]))
    return imgs

def extract_markdown_links(text: str) -> list[tuple]:
    imgs = []
    matches = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)    
    for match in matches: 
        imgs.append((match[0], match[1]))
    return imgs