import unittest
from textnode import (
    TextNode,
    TextType,
    text_node_to_html_node,
    extract_markdown_images,
    extract_markdown_links
)


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    def test_eq_different_text(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Goodbye", TextType.BOLD)
        self.assertNotEqual(node, node2)
    def test_url_defaults_to_none(self):
        node = TextNode("Hello", TextType.TEXT)
        self.assertIsNone(node.url)
    def test_eq_different_text_type(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.ITALIC)
        self.assertNotEqual(node, node2)    
    def test_eq_different_url(self):
        node = TextNode("Google", TextType.LINK, "https://google.com")
        node2 = TextNode("Google", TextType.LINK, "https://bing.com")
        self.assertNotEqual(node, node2)    
    def test_eq_url_vs_none(self):
        node = TextNode("Google", TextType.LINK, "https://google.com")
        node2 = TextNode("Google", TextType.LINK)
        self.assertNotEqual(node, node2)   
    
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")

    def test_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")

    def test_code(self):
        node = TextNode("print('hello')", TextType.CODE)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('hello')")

    def test_link(self):
        node = TextNode("Google", TextType.LINK, "https://google.com")
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Google")
        self.assertEqual(html_node.props, {"href": "https://google.com"})

    def test_image(self):
        node = TextNode("A picture of a cat", TextType.IMAGE, "cat.png")
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "cat.png", "alt": "A picture of a cat"}
        )

    def test_invalid_text_type(self):
        node = TextNode("Invalid", "invalid_type")

        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

    # Extract a single Markdown image.
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches
        )

    # Extract multiple images from the same string.
    def test_extract_multiple_markdown_images(self):
        text = (
            "![cat](cat.png) and "
            "![dog](dog.png)"
        )
        matches = extract_markdown_images(text)

        self.assertEqual(
            [("cat", "cat.png"), ("dog", "dog.png")],
            matches
        )

    # Return an empty list when no images exist.
    def test_extract_no_markdown_images(self):
        matches = extract_markdown_images("Just some regular text.")
        self.assertEqual([], matches)

    # Extract a single Markdown link.
    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)"
        )
        self.assertListEqual(
            [("to boot dev", "https://www.boot.dev")],
            matches
        )

    # Extract multiple links from the same string.
    def test_extract_multiple_markdown_links(self):
        text = (
            "[Boot.dev](https://www.boot.dev) and "
            "[YouTube](https://www.youtube.com)"
        )
        matches = extract_markdown_links(text)

        self.assertEqual(
            [
                ("Boot.dev", "https://www.boot.dev"),
                ("YouTube", "https://www.youtube.com")
            ],
            matches
        )

    # Return an empty list when no links exist.
    def test_extract_no_markdown_links(self):
        matches = extract_markdown_links("Just some regular text.")
        self.assertEqual([], matches)

    # Images must not accidentally be extracted as regular links.
    def test_extract_links_excludes_images(self):
        text = (
            "![cat](cat.png) and "
            "[Google](https://google.com)"
        )
        matches = extract_markdown_links(text)

        self.assertEqual(
            [("Google", "https://google.com")],
            matches
        )

    # An image can have empty alt text.
    def test_extract_image_empty_alt_text(self):
        matches = extract_markdown_images("![](image.png)")
        self.assertEqual([("", "image.png")], matches)

    # A link can have empty anchor text.
    def test_extract_link_empty_anchor_text(self):
        matches = extract_markdown_links("[](https://google.com)")
        self.assertEqual([("", "https://google.com")], matches)



if __name__ == "__main__":
    unittest.main()