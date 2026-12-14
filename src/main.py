from textnode import TextNode, TextType

text: str = "This is some anchor text"
text_type: TextType = TextType.LINK
url: str = "https://www.boot.dev"


def main() -> None:
    TestNode = TextNode(text, text_type, url)
    print(TestNode)

main()