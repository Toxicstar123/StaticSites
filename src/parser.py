from textnode import TextNode, TextType
delim_type: dict = {"`": TextType.CODE,
                    "**": TextType.BOLD,
                    "_": TextType.ITALIC}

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
                
