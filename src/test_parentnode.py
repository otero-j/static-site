
import unittest
from parentnode import ParentNode
from leafnode import LeafNode


class TestParentNode(unittest.TestCase):

    def test_parent_to_html_with_one_child(self):
        node = ParentNode("p", [
            LeafNode(None, "Hello, world!")
        ])
        self.assertEqual(
            node.to_html(),
            "<p>Hello, world!</p>"
        )

    def test_parent_to_html_with_multiple_children(self):
        node = ParentNode("p", [
            LeafNode(None, "Hello, "),
            LeafNode("b", "world!"),
        ])
        self.assertEqual(
            node.to_html(),
            "<p>Hello, <b>world!</b></p>"
        )

    def test_parent_to_html_with_nested_parent(self):
        node = ParentNode("div", [
            ParentNode("p", [
                LeafNode(None, "This is a paragraph.")
            ]),
            ParentNode("p", [
                LeafNode(None, "This is another paragraph.")
            ]),
        ])
        self.assertEqual(
            node.to_html(),
            "<div><p>This is a paragraph.</p><p>This is another paragraph.</p></div>"
        )

    def test_parent_to_html_with_properties(self):
        node = ParentNode(
            "div",
            [LeafNode(None, "Hello!")],
            {"class": "container"}
        )
        self.assertEqual(
            node.to_html(),
            '<div class="container">Hello!</div>'
        )

    def test_parent_to_html_with_nested_properties(self):
        node = ParentNode("div", [
            ParentNode("p", [
                LeafNode(None, "Hello!")
            ], {"class": "paragraph"})
        ], {"id": "main"})
        self.assertEqual(
            node.to_html(),
            '<div id="main"><p class="paragraph">Hello!</p></div>'
        )

    def test_parent_to_html_missing_tag(self):
        node = ParentNode(None, [
            LeafNode(None, "Hello!")
        ])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_to_html_missing_children(self):
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_to_html_empty_children(self):
        node = ParentNode("div", [])
        self.assertEqual(
            node.to_html(),
            "<div></div>"
        )


if __name__ == "__main__":
    unittest.main()
