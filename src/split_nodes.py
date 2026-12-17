
from textnode import TextNode, TextType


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
