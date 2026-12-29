
import unittest
from textnode import TextNode, TextType
from split_nodes import (
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link
)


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

    def test_split_nodes_image(self):
        node = TextNode(
            "This is text with an ![image](https://example.com/image.png) inside",
            TextType.TEXT
        )
        result = split_nodes_image([node])

        expected = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://example.com/image.png"),
            TextNode(" inside", TextType.TEXT)
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_multiple_images(self):
        node = TextNode(
            "![first](first.png) and ![second](second.png)",
            TextType.TEXT
        )
        result = split_nodes_image([node])

        expected = [
            TextNode("first", TextType.IMAGE, "first.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("second", TextType.IMAGE, "second.png")
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_image_at_start(self):
        node = TextNode("![image](image.png) after", TextType.TEXT)
        result = split_nodes_image([node])

        expected = [
            TextNode("image", TextType.IMAGE, "image.png"),
            TextNode(" after", TextType.TEXT)
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_image_at_end(self):
        node = TextNode("Before ![image](image.png)", TextType.TEXT)
        result = split_nodes_image([node])

        expected = [
            TextNode("Before ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "image.png")
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_consecutive_images(self):
        node = TextNode(
            "![first](first.png)![second](second.png)",
            TextType.TEXT
        )
        result = split_nodes_image([node])

        expected = [
            TextNode("first", TextType.IMAGE, "first.png"),
            TextNode("second", TextType.IMAGE, "second.png")
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_image_no_images(self):
        node = TextNode("Just regular text", TextType.TEXT)
        result = split_nodes_image([node])

        self.assertEqual(result, [node])

    def test_split_nodes_image_preserves_non_text_nodes(self):
        node = TextNode("already an image", TextType.IMAGE, "image.png")
        result = split_nodes_image([node])

        self.assertEqual(result, [node])

    def test_split_nodes_image_multiple_input_nodes(self):
        nodes = [
            TextNode("First ![image](one.png)", TextType.TEXT),
            TextNode("Second ![image](two.png)", TextType.TEXT)
        ]
        result = split_nodes_image(nodes)

        expected = [
            TextNode("First ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "one.png"),
            TextNode("Second ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "two.png")
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_link(self):
        node = TextNode(
            "This is text with a [link](https://example.com) inside",
            TextType.TEXT
        )
        result = split_nodes_link([node])

        expected = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://example.com"),
            TextNode(" inside", TextType.TEXT)
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_multiple_links(self):
        node = TextNode(
            "[first](first.com) and [second](second.com)",
            TextType.TEXT
        )
        result = split_nodes_link([node])

        expected = [
            TextNode("first", TextType.LINK, "first.com"),
            TextNode(" and ", TextType.TEXT),
            TextNode("second", TextType.LINK, "second.com")
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_link_at_start(self):
        node = TextNode("[link](link.com) after", TextType.TEXT)
        result = split_nodes_link([node])

        expected = [
            TextNode("link", TextType.LINK, "link.com"),
            TextNode(" after", TextType.TEXT)
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_link_at_end(self):
        node = TextNode("Before [link](link.com)", TextType.TEXT)
        result = split_nodes_link([node])

        expected = [
            TextNode("Before ", TextType.TEXT),
            TextNode("link", TextType.LINK, "link.com")
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_link_no_links(self):
        node = TextNode("Just regular text", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])

    def test_split_nodes_link_preserves_non_text_nodes(self):
        node = TextNode("already bold", TextType.BOLD)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])

    def test_split_nodes_link_multiple_input_nodes(self):
        nodes = [
            TextNode("First [link](one.com)", TextType.TEXT),
            TextNode("Second [link](two.com)", TextType.TEXT)
        ]
        result = split_nodes_link(nodes)

        expected = [
            TextNode("First ", TextType.TEXT),
            TextNode("link", TextType.LINK, "one.com"),
            TextNode("Second ", TextType.TEXT),
            TextNode("link", TextType.LINK, "two.com")
        ]

        self.assertEqual(result, expected)

    def test_split_nodes_link_does_not_match_images(self):
        node = TextNode("![image](image.png)", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])

if __name__ == "__main__":
    unittest.main()
