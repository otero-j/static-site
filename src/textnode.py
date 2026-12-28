from enum import Enum
from leafnode import LeafNode
import re

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"
  
class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url
    def __eq__(self, other):
      return (
          self.text == other.text
          and self.text_type == other.text_type
          and self.url == other.url
      )

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"

def text_node_to_html_node(text_node):
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)

    if text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)

    if text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)

    if text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)

    if text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, {"href": text_node.url})

    if text_node.text_type == TextType.IMAGE:
        return LeafNode(
            "img",
            "",
            {"src": text_node.url, "alt": text_node.text}
        )

    raise ValueError(f"Invalid TextType: {text_node.text_type}")


def extract_markdown_images(text):
    # Capture the image's alt text and URL.
    image_pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"

    # Return all matches as (alt_text, URL) tuples.
    return re.findall(image_pattern, text)


def extract_markdown_links(text):
    # Capture link text and URL, excluding image syntax.
    link_pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"

    # Return all matches as (anchor_text, URL) tuples.
    return re.findall(link_pattern, text)
