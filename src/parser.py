from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode]) -> list[TextNode]:
    nodes = old_nodes
    changed: bool = True
    while changed:
        new_nodes: list[TextNode] = []
        changed = False

        for node in nodes:
            if node.tex_type != TextType.PLAIN:
                new_nodes.append(node)
            else:
                # If code present
                if "`" in node.text:
                    if node.text.count("`") % 2:
                        raise Exception("Invalid markdown syntax, uneven number of delimiters")
                    else:
                        changed = True
                        new_nodes.extend(split_nodes_delimiter_helper(node, "`", TextType.CODE))
                # If bold present
                elif "**" in node.text:
                    if node.text.count("**") % 2:
                        raise Exception("Invalid markdown syntax, uneven number of delimiters")
                    else:
                        changed = True
                        new_nodes.extend(split_nodes_delimiter_helper(node, "**", TextType.BOLD))
                # If italic present
                elif "_" in node.text:
                    if node.text.count("_") % 2:
                        raise Exception("Invalid markdown syntax, uneven number of delimiters")
                    else:
                        changed = True
                        new_nodes.extend(split_nodes_delimiter_helper(node, "_", TextType.ITALIC))
                # Else assume plaintext
                else:
                    new_nodes.append(node)

            nodes = new_nodes

    return new_nodes

def split_nodes_delimiter_helper(node: TextNode, delimiter: str, text_type: TextType) -> list[TextNode]:
    output_nodes = []
    res = node.text.split(delimiter)
    for item in res:
        if item.startswith(" ") or item.endswith(" "):
            output_nodes.append(TextNode(item, TextType.PLAIN))
        elif item:
            output_nodes.append(TextNode(item, text_type))
    return output_nodes