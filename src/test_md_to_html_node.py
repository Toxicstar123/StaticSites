import unittest
from markdown_to_html_node import markdown_to_html_node

class TestTextNode(unittest.TestCase):
    def test_header(self):
        md = "# This is a header with **bold** text."
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>This is a header with <b>bold</b> text.</h1></div>"
        )

    def test_header_2(self):
        md = "## This is a header with **bold** text."
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>This is a header with <b>bold</b> text.</h2></div>"
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_quote(self):
        md = """
> This
>is
> a
>quote
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote</blockquote></div>"
        )

    def test_ulist(self):
        md = """
This is an unordered list.

- Banana
- Pen
- Existence
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is an unordered list.</p><ul><li>Banana</li><li>Pen</li><li>Existence</li></ul></div>"
        )

    def test_olist(self):
        md = """
This is an ordered list.

1. Banana
2. Pen
3. Existence
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is an ordered list.</p><ol><li>Banana</li><li>Pen</li><li>Existence</li></ol></div>"
        )

    def test_combined_lists(self):
        md = """
This is an unordered list.

- Banana
- Pen
- Existence

And this is an ordered list.

1. Banana
2. Pen
3. Existence
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is an unordered list.</p><ul><li>Banana</li><li>Pen</li><li>Existence</li></ul><p>And this is an ordered list.</p><ol><li>Banana</li><li>Pen</li><li>Existence</li></ol></div>"
        )

    def test_combined_lists_with_inline(self):
        md = """
This is an **unordered** list.

- Banana
- Pen
- Existence

And this is an _ordered_ list.

1. Banana
2. Pen
3. Existence
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is an <b>unordered</b> list.</p><ul><li>Banana</li><li>Pen</li><li>Existence</li></ul><p>And this is an <i>ordered</i> list.</p><ol><li>Banana</li><li>Pen</li><li>Existence</li></ol></div>"
        )


if __name__ == "__main__":
    unittest.main()