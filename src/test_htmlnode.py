import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

# Always start function name with test_...
class TestTextNode(unittest.TestCase):
    def test_to_html(self):
        node = HTMLNode()
        exp = None
        try:
            node.to_html()
        except NotImplementedError as e:
            exp = e
        # Assert that function failed and that the error is correct
        self.assertEqual(type(exp), NotImplementedError)

    def test_print(self):
        node = HTMLNode("tag", "test")
        res = repr(node)
        self.assertEqual(res, "HTMLNode(tag, test, None, None)")

    def test_props_to_html(self):
        props = {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        node = HTMLNode(props=props)
        res = node.props_to_html()
        exp = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(res, exp)

    # Test how children get printed out
    def test_print_children(self):
        node = HTMLNode()
        node2 = HTMLNode()
        node3 = HTMLNode(children=[node, node2])
        res = repr(node3)
        exp = "HTMLNode(None, None, [HTMLNode(None, None, None, None), HTMLNode(None, None, None, None)], None)"
        self.assertEqual(res, exp)


    # Test LeafNodes
    def test_leaf_to_html(self):
        node = LeafNode(tag="p", value="Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_error(self):
        node = LeafNode(None, "p")
        exp = None
        try:
            node.to_html()
        except ValueError as e:
            exp = e
        self.assertEqual(type(exp), ValueError)

    def test_leaf_to_html_props(self):
        node = LeafNode(tag="a", value="Click me!", props={"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

    def test_leaf_repr(self):
        node = LeafNode(tag="a", value="Click me!", props={"href": "https://www.google.com"})
        self.assertEqual(repr(node), "LeafNode(a, Click me!, {'href': 'https://www.google.com'})")


    # Test ParentNode
    def test_parent_error_tag(self):
        node = LeafNode(tag="p", value="Hello, world!")
        nodep = ParentNode(tag=None, children=[node])
        exp = None
        try:
            nodep.to_html()
        except ValueError as e:
            exp = e
        self.assertEqual(type(exp), ValueError)

    def test_parent_error_children(self):
        nodep = ParentNode("p", None)
        exp = None
        try:
            nodep.to_html()
        except ValueError as e:
            exp = e
        self.assertEqual(type(exp), ValueError)

    def test_to_html_with_children(self):
        child_node = LeafNode(tag="span", value="child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode(tag="b", value="grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_grandchildren_and_props(self):
        grandchild_node = LeafNode(tag="b", value="grandchild", props={"href": "https://www.google.com"})
        child_node = ParentNode("span", [grandchild_node], props={"href": "https://www.google.com"})
        parent_node = ParentNode("div", [child_node], props={"href": "https://www.google.com"})
        self.assertEqual(
            parent_node.to_html(),
            '<div href="https://www.google.com"><span href="https://www.google.com"><b href="https://www.google.com">grandchild</b></span></div>',
        )

    def test_to_html_1_1_child_2_0_grandchild(self):
        gran1_node = LeafNode("gran1", "b")
        gran2_node = LeafNode("gran2", "i")
        child1_node = ParentNode("span", [gran1_node, gran2_node])
        child2_node = LeafNode("child2", "p")
        parent_node = ParentNode("div", [child1_node, child2_node])
        self.assertEqual(
            parent_node.to_html(),
            '<div><span><b>gran1</b><i>gran2</i></span><p>child2</p></div>'
        )

    def test_to_html_1_1_child_0_2_grandchild(self):
        gran1_node = LeafNode("gran1", "b")
        gran2_node = LeafNode("gran2", "i")
        child2_node = ParentNode("span", [gran1_node, gran2_node])
        child1_node = LeafNode("child1", "p")
        parent_node = ParentNode("div", [child1_node, child2_node])
        self.assertEqual(
            parent_node.to_html(),
            '<div><p>child1</p><span><b>gran1</b><i>gran2</i></span></div>'
        )
 

if __name__ == "__main__":
    unittest.main()