"""Hospital Doctor Reporting Structure (`doctor_tree.py`)."""


class DoctorNode:
    """Represents a single doctor in the hospital reporting tree."""

    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    """Manages the hospital doctor hierarchy and recursive traversals."""

    def __init__(self):
        self.root = None

    def insert(self, parent_name, doctor_name, side, current_node=None, _is_root_call=True):
        """Recursively insert a doctor under `parent_name` on the 'left' or 'right' side."""
        if not isinstance(side, str) or side.strip().lower() not in ("left", "right"):
            print(f"Error: Invalid side '{side}'. Side must be 'left' or 'right'.")
            return False

        side_clean = side.strip().lower()

        if self.root is None:
            print("Error: Tree has no root doctor yet. Set tree.root first.")
            return False

        if current_node is None:
            current_node = self.root

        if current_node.name == parent_name:
            if side_clean == "left":
                if current_node.left is None:
                    current_node.left = DoctorNode(doctor_name)
                    return True
                print(
                    f"Error: Left report of {parent_name} is already occupied by {current_node.left.name}."
                )
                return False

            if current_node.right is None:
                current_node.right = DoctorNode(doctor_name)
                return True
            print(
                f"Error: Right report of {parent_name} is already occupied by {current_node.right.name}."
            )
            return False

        found_left = False
        found_right = False

        if current_node.left is not None:
            found_left = self.insert(
                parent_name,
                doctor_name,
                side_clean,
                current_node.left,
                _is_root_call=False,
            )

        if not found_left and current_node.right is not None:
            found_right = self.insert(
                parent_name,
                doctor_name,
                side_clean,
                current_node.right,
                _is_root_call=False,
            )

        if not found_left and not found_right:
            if _is_root_call:
                print(f"Error: Parent doctor '{parent_name}' not found in the tree.")
            return False

        return True

    def preorder(self, node):
        """Return list of doctor names in preorder traversal (Root -> Left -> Right)."""
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        """Return list of doctor names in inorder traversal (Left -> Root -> Right)."""
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        """Return list of doctor names in postorder traversal (Left -> Right -> Root)."""
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]


if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")

    # Standard insertions
    assert tree.insert("Dr. Croft", "Dr. Goldsmith", "right") is True
    assert tree.insert("Dr. Croft", "Dr. Phan", "left") is True
    assert tree.insert("Dr. Phan", "Dr. Carson", "right") is True
    assert tree.insert("Dr. Phan", "Dr. Morgan", "left") is True

    # Verify traversals
    assert tree.preorder(tree.root) == [
        "Dr. Croft",
        "Dr. Phan",
        "Dr. Morgan",
        "Dr. Carson",
        "Dr. Goldsmith",
    ]
    assert tree.inorder(tree.root) == [
        "Dr. Morgan",
        "Dr. Phan",
        "Dr. Carson",
        "Dr. Croft",
        "Dr. Goldsmith",
    ]
    assert tree.postorder(tree.root) == [
        "Dr. Morgan",
        "Dr. Carson",
        "Dr. Phan",
        "Dr. Goldsmith",
        "Dr. Croft",
    ]

    print("Preorder:", tree.preorder(tree.root))
    print("Inorder:", tree.inorder(tree.root))
    print("Postorder:", tree.postorder(tree.root))

    # Edge cases: non-existent parent, invalid side, occupied slot, empty tree
    assert tree.insert("Dr. Unknown", "Dr. Lee", "left") is False
    assert tree.insert("Dr. Croft", "Dr. Lee", "middle") is False
    assert tree.insert("Dr. Croft", "Dr. Lee", "left") is False

    empty_tree = DoctorTree()
    assert empty_tree.preorder(empty_tree.root) == []
    assert empty_tree.insert("Dr. Croft", "Dr. Lee", "left") is False

    print("All DoctorTree tests passed.")

# Test your hash table implementation here.  
