import unittest
from textnode import TextNode, TextType
from parser import split_nodes_delimiter

# Always start function name with test_...
class TestTextNode(unittest.TestCase):
    def test_code(self):
        node = TextNode("This is text with a `code block` word", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes, [
        TextNode("This is text with a ", TextType.PLAIN),
        TextNode("code block", TextType.CODE),
        TextNode(" word", TextType.PLAIN),
    ])

    def test_bold(self):
        node = TextNode("This is text with a **bold block** word", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes, [
        TextNode("This is text with a ", TextType.PLAIN),
        TextNode("bold block", TextType.BOLD),
        TextNode(" word", TextType.PLAIN),
    ])

    def test_italic(self):
        node = TextNode("This is text with an _italic block_ word", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes, [
        TextNode("This is text with an ", TextType.PLAIN),
        TextNode("italic block", TextType.ITALIC),
        TextNode(" word", TextType.PLAIN),
    ])

    def test_misslabeled_node(self):
        node = TextNode("**bold**", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes, [TextNode("bold", TextType.BOLD)])

    def test_multiple_blocks_in_1_node(self):
        node = TextNode("word **bold** worder _italic_", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes,
                          [TextNode("word ", TextType.PLAIN),
                           TextNode("bold", TextType.BOLD),
                           TextNode(" worder ", TextType.PLAIN),
                           TextNode("italic", TextType.ITALIC),])

    def test_multiple_blocks_in_1_node_reversed(self):
        node = TextNode("word _italic_ worder **bold**", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes,
                          [TextNode("word ", TextType.PLAIN),
                           TextNode("italic", TextType.ITALIC),
                           TextNode(" worder ", TextType.PLAIN),
                           TextNode("bold", TextType.BOLD),])

    def test_multiple_nodes(self):
        b_node = TextNode("**bold**", TextType.BOLD)
        i_node = TextNode("_italic_", TextType.ITALIC)
        c_node = TextNode("`code`", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([b_node, i_node, c_node])
        self.assertEqual(new_nodes, [
            TextNode("bold", TextType.BOLD),
            TextNode("italic", TextType.ITALIC),
            TextNode("code", TextType.CODE)
        ])

    def test_plaintext(self):
        node = TextNode("Hi", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes, [TextNode("Hi", TextType.PLAIN)])

    def test_typo(self):
        node = TextNode("Hi `oops", TextType.PLAIN)
        exp = None
        try:
            new_nodes = split_nodes_delimiter([node])
        except Exception as e:
            exp = e
        self.assertEqual(type(exp), Exception)

    def test_nested_inline(self):
        node = TextNode("This is an _italic and **bold** word_.", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node])
        self.assertEqual(new_nodes, [
            TextNode("This is an ", TextType.PLAIN),
            TextNode("italic and ", TextType.ITALIC),
            TextNode("bold", TextType.BOLD),
            TextNode(" word", TextType.ITALIC),
            TextNode(".", TextType.PLAIN)
        ])



if __name__ == "__main__":
    unittest.main()