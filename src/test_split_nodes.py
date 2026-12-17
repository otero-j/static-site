
import unittest
from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter


class TestSplitNodesDelimiter(unittest.TestCase):

    # Plain text without delimiters should remain unchanged.
    def test_no_delimiter(self):
        node = TextNode("Just plain text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [
            TextNode("Just plain text", TextType.TEXT)
        ])

    # Text surrounded by a delimiter becomes a formatted node.
    def test_bold(self):
        node = TextNode("This is **bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ])

    # Italic formatting uses the same function with a different delimiter.
    def test_italic(self):
        node = TextNode("This is _italic_ text", TextType.TEXT)
        result = split_nodes_delimiter([node], "_", TextType.ITALIC)

        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text", TextType.TEXT)
        ])

    # Code formatting uses backticks as its delimiter.
    def test_code(self):
        node = TextNode("This is `code` text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.TEXT)
        ])

    # Multiple formatted sections in one text node should all be converted.
    def test_multiple_formatted_sections(self):
        node = TextNode(
            "This is **bold** and **more bold** text",
            TextType.TEXT
        )
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("more bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ])

    # Nodes that are already formatted should be preserved as-is.
    def test_preserve_non_text_nodes(self):
        node = TextNode("Already bold", TextType.BOLD)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [node])
        self.assertIs(result[0], node)

    # Multiple original nodes should be processed in order.
    def test_multiple_old_nodes(self):
        node1 = TextNode("Hello **world**", TextType.TEXT)
        node2 = TextNode("Already italic", TextType.ITALIC)

        result = split_nodes_delimiter(
            [node1, node2],
            "**",
            TextType.BOLD
        )

        self.assertEqual(result, [
            TextNode("Hello ", TextType.TEXT),
            TextNode("world", TextType.BOLD),
            TextNode("Already italic", TextType.ITALIC)
        ])

    # An opening delimiter without a closing delimiter is invalid.
    def test_unclosed_delimiter(self):
        node = TextNode("This is **bold text", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    # An empty formatted section should not create an empty node.
    def test_empty_formatted_section(self):
        node = TextNode("Before **** after", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [
            TextNode("Before ", TextType.TEXT),
            TextNode(" after", TextType.TEXT)
        ])

    # Empty input should produce an empty output list.
    def test_empty_input(self):
        result = split_nodes_delimiter([], "**", TextType.BOLD)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
