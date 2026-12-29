
from textnode import (
    TextNode,
    TextType,
    extract_markdown_images,
    extract_markdown_links
)


def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType
) -> list[TextNode]:

    # Store the resulting nodes here; this is a new list.
    new_nodes = []

    # Process every node from the original list.
    for old_node in old_nodes:

        # Only split plain text nodes; preserve other node types.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        # Split the text wherever the delimiter appears.
        sections = old_node.text.split(delimiter)

        # Delimiters must occur in pairs; an odd count is invalid.
        if len(sections) % 2 == 0:
            raise ValueError("Invalid Markdown: unclosed delimiter")

        # Alternate between plain text and formatted text.
        for i, section in enumerate(sections):

            # Ignore empty sections instead of creating empty nodes.
            if section == "":
                continue

            # Even positions are plain text; odd positions are formatted.
            if i % 2 == 0:
                new_nodes.append(TextNode(section, TextType.TEXT))
            else:
                new_nodes.append(TextNode(section, text_type))

    # Return all converted nodes in their original order.
    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        # Preserve nodes that aren't plain text.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        images = extract_markdown_images(old_node.text)

        # Keep the original node if there are no images.
        if not images:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text

        for image_alt, image_url in images:
            image_markdown = f"![{image_alt}]({image_url})"
            sections = remaining_text.split(image_markdown, 1)

            # Add text before the image, if present.
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))

            # Replace the Markdown image with an IMAGE node.
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_url))
            remaining_text = sections[1]

        # Add any text after the final image.
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        # Preserve nodes that aren't plain text.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        links = extract_markdown_links(old_node.text)

        # Keep the original node if there are no links.
        if not links:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text

        for link_text, link_url in links:
            link_markdown = f"[{link_text}]({link_url})"
            sections = remaining_text.split(link_markdown, 1)

            # Add text before the link, if present.
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))

            # Replace the Markdown link with a LINK node.
            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
            remaining_text = sections[1]

        # Add any text after the final link.
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes