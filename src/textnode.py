from enum import Enum
from htmlnode import LeafNode

# Enum for inline text types
class TextType(Enum):
    PLAIN = "text(plain)"
    BOLD = "**Bold text**"
    ITALIC = "_Italic text_"
    CODE = "`Code text`"
    LINK = "[anchor text](url)"
    IMAGE = "![alt text](url)"

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str| None = None) -> None:
        self.text = text
        self.tex_type = text_type
        self.url = url

    def __eq__(self, value: "TextNode") -> bool:
        if self.text == value.text and self.tex_type == value.tex_type and self.url == value.url:
            return True
        else:
            return False

    def __repr__(self):
        return f"TextNode({self.text}, {self.tex_type.value}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.tex_type:
        case TextType.PLAIN:
            return LeafNode(text_node.text)
        case TextType.BOLD:
            return LeafNode(text_node.text, "b")
        case TextType.ITALIC:
            return LeafNode(text_node.text, "i")
        case TextType.CODE:
            return LeafNode(text_node.text, "code")
        case TextType.LINK:
            return LeafNode(text_node.text, "a", {"href": f"{text_node.url}"})
        case TextType.IMAGE:
            return LeafNode("", "img", {"src": f"{text_node.url}", "alt": f"{text_node.text}"})
        case _:
            raise Exception("Unrecognised text type")
