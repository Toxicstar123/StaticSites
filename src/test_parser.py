import unittest
from textnode import TextNode, TextType
from parser import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes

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


    # Test images and urls
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_multiple_images(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        matches = extract_markdown_images(text)
        self.assertListEqual([("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.boot.dev)"
        )
        self.assertListEqual([("link", "https://www.boot.dev")], matches)

    def test_multiple_links(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        matches = extract_markdown_links(text)
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_combination(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev) and a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        links = extract_markdown_links(text)
        images = extract_markdown_images(text)
        matches = links.copy()
        matches.extend(images)
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev"), ("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")], matches)

    #Test image and link splitters
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_dupe_image(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.PLAIN,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_mult_nodes(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        node2 = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        new_nodes = split_nodes_image([node, node2])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_combined_funcs_img_bold(self):  
        node = TextNode("This is **bold** text with an ![image](https://i.imgur.com/zjjcJKZ.png), wow!", TextType.PLAIN) 
        temp_nodes = split_nodes_image([node])
        new_nodes = split_nodes_delimiter(temp_nodes)
        self.assertListEqual([
            TextNode("This is ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" text with an ", TextType.PLAIN),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(", wow!", TextType.PLAIN),
        ], new_nodes) 

    def test_combined_funcs_bold_img(self):
        node = TextNode("This is **bold** text with an ![image](https://i.imgur.com/zjjcJKZ.png), wow!", TextType.PLAIN) 
        new_nodes = split_nodes_image(split_nodes_delimiter([node]))
        self.assertListEqual([
            TextNode("This is ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" text with an ", TextType.PLAIN),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(", wow!", TextType.PLAIN),
        ], new_nodes) 

    def test_split_links(self):
        node = TextNode("This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)", TextType.PLAIN)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([
                TextNode("This is text with a link ", TextType.PLAIN),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.PLAIN),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),   
        ], new_nodes) 

    def test_combined_funcs_img_link(self):
        node = TextNode("This is text with a link [to boot dev](https://www.boot.dev) and an ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.PLAIN)
        new_nodes = split_nodes_link(split_nodes_image([node]))
        self.assertListEqual([
                TextNode("This is text with a link ", TextType.PLAIN),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png") 
        ], new_nodes) 

    # Test text_to_textnodes()
    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        self.assertListEqual([
                TextNode("This is ", TextType.PLAIN),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.PLAIN),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.PLAIN),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.PLAIN),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.PLAIN),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ], nodes)


if __name__ == "__main__":
    unittest.main()