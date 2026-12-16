import unittest
from block_splitter import markdown_to_blocks, block_to_block_type, BlockType


class TestTextNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_stripping(self):
        md = """
This paragraph has trailing spaces.   

      This paragraph has leading spaces.

There are excessive newlines after this paragraph.





"""
        blocks = markdown_to_blocks(md)
        self.assertEqual([
            "This paragraph has trailing spaces.",
            "This paragraph has leading spaces.",
            "There are excessive newlines after this paragraph.",
        ], blocks)

    def test_incorrect_spacing(self):
        md = """
This paragraph is normal.





This paragraph is too far away.
"""
        blocks = markdown_to_blocks(md)
        self;self.assertEqual([
            "This paragraph is normal.",
            "This paragraph is too far away.",
        ], blocks)

    def test_incorrect_newlines(self):
        md = """
# This is a header.
#
## This is a second header with a typo.

### This is a third header.
"""
        blocks = markdown_to_blocks(md)
        self;self.assertEqual([
            "# This is a header.\n#\n## This is a second header with a typo.",
            "### This is a third header.",
        ], blocks)

    # Test BlockTypes
    def test_header(self):
        block = "### This is a header"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.HEADING)

    def test_short_header(self):
        block = "# Hi"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.HEADING)

    def test_excessive_sharps(self):
        block = "####### These are too many sharps"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_empty_header(self):
        block = "###"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_code(self):
        block = "```print('Hello world!')```"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.CODE)

    def test_incorrect_code(self):
        block = "```print('Hello world!')``"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_quote(self):
        block = ">This\n> is\n>a\n> quote"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.QUOTE)

    def test_incorrect_quote(self):
        block = ">This\n> is\na\n> quote"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_ulist(self):
        block = "- This\n- is\n- a\n- ulist"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.ULIST)

    def test_incorrect_ulsit(self):
        block = "- This\n- is\na\n- ulist"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_incorrect_ulsit_spacing(self):
        block = "- This\n- is\n-a\n- ulist"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_olist(self):
        block = "1. This\n2. is\n3. a\n4. olist"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.OLIST)

    def test_incorrect_olsit(self):
        block = "1. This\n2. is\na\n4. olist"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_incorrect_olsit_spacing(self):
        block = "1. This\n2. is\n3.a\n4. olist"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_incorrect_olsit_numbering(self):
        block = "1. This\n2. is\n5. a\n4. olist"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)

    def test_paragraph(self):
        block = "This is a paragraph"
        res = block_to_block_type(block)
        self.assertEqual(res, BlockType.PARA)


if __name__ == "__main__":
    unittest.main()