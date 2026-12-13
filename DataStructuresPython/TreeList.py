"""Part A starter for the AVL tree list assignment.

Use Python 3.15.2. Complete the constructors and implement each method
marked with pass. Keep the supplied method
signatures and fields. You may add helper methods and fields.
"""

# username1 - university username of the first student
# id1       - ID number of the first student
# name1     - full name of the first student
# username2 - university username of the second student, if applicable
# id2       - ID number of the second student, if applicable
# name2     - full name of the second student, if applicable


class AVLNode:
    """A real AVL node or the shared virtual node."""

    def __init__(self, value: str | None):
        """Store value and initialize the node's links, height, and size."""
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        self.height = -1
        self.size = 0
        # TODO Set the links, height, and size for your real and virtual nodes.

    def is_real_node(self) -> bool:
        """Return True for a real node and False for the virtual node."""
        pass


class TreeList:
    """A zero-indexed list backed by an AVL tree.

    Eager trees maintain every subtree size. Lazy trees may leave the stored
    sizes on the left spine stale and use the finger methods for indexed
    retrieval and insertion.
    """

    def __init__(self, is_lazy: bool):
        """Initialize an empty tree with one shared virtual node."""
        # is_lazy is True for a lazy tree and False for an eager (not lazy) tree.
        self.is_lazy = is_lazy
        self.root = None
        self.min_node = None #for finger tree implementations

        
    def length(self) -> int:
        if self.is_lazy == False:
            return self.root.size
        
        #TODO: Implement the lazy size calculation for a lazy tree.
        #else:
            # go to min 
            # lazy_size_calc(height) - all the way up 

    #def lazy_size_calc(height: int) -> int:
    def select(self, i: int, node: AVLNode) -> tuple[AVLNode | None, int]:
        #TODO: Implement the select function to find the node at index i starting from the given node.
        #needs to be different for lazy and non-lazy trees.
        """Return (node, search_time) for index i, starting at node.

        For an invalid index, return None as the node and count the path
        through the virtual gap.
        """
        pass

    def retrieve(self, i: int) -> tuple[AVLNode | None, int]:
        """Return (node, search_time), searching from the root.

        For an invalid index, return None as the node and count the path
        through the virtual gap. An empty tree has search_time 1.
        """
        if self.root is None:
            return (None, 1)
        else:
            return self.select(i, self.root)
            


    def finger_retrieve(self, i: int) -> tuple[AVLNode | None, int]:
        """Return (node, search_time) for index i, starting at the first node.

        Use the same conventions as retrieve for missing indices and empty trees.
        """
        if self.root is None:
            return (None, 1)
        else:
            return self.select(i, self.min_node)

    def insert(self, i: int, s: str) -> tuple[AVLNode, int, int, int, int]:
        """Insert value s at index i, starting the search at the root.

        Return (node, search_time, rotations, upwards_traversals, size_updates).
        The node in the result is the newly inserted node.
        """
        pass

    def finger_insert(self, i: int, s: str) -> tuple[AVLNode, int, int, int, int]:
        """Insert value s at index i, starting the search at the first node.

        Return the same five items as insert.
        """
        pass

    def delete(self, x: AVLNode):
        """Delete the given node by reference."""
        pass

    def list_to_array(self) -> list[str]:
        """Return values in index order."""
        pass

    def first(self) -> AVLNode | None:
        """Return the first node, or None if empty."""
        pass

    def last(self) -> AVLNode | None:
        """Return the last node, or None if empty."""
        pass

    def get_root(self) -> AVLNode | None:
        """return the root of the tree"""
        pass

    def get_height(self) -> int:
        """Return the tree height, or -1 if empty."""
        pass

    def search(self, val: str) -> int:
        """Return the first index containing val, or -1 if absent."""
        pass
