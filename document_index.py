"""
Document Index System backed by a Binary Search Tree (BST).

Each node stores document metadata keyed by a unique integer `doc_id`:
- Smaller `doc_id` values are placed in the left subtree.
- Larger `doc_id` values are placed in the right subtree.
"""


class DocumentNode:
    """Represents a single document entry inside the Binary Search Tree."""

    def __init__(self, doc_id: int, title: str, category: str, size_kb: int) -> None:
        # Unique numeric identifier used to order nodes in the BST
        self.doc_id = doc_id
        # Document title or filename
        self.title = title
        # Category or department label (e.g., Finance, Legal, Engineering)
        self.category = category
        # File size measured in kilobytes (KB)
        self.size_kb = size_kb
        # Pointers to left and right child nodes
        self.left: "DocumentNode | None" = None
        self.right: "DocumentNode | None" = None

    def __str__(self) -> str:
        """Formats the document node into a readable single-line summary."""
        return (
            f"[ID: {self.doc_id}] {self.title} | "
            f"Category: {self.category} | Size: {self.size_kb} KB"
        )


class DocumentIndexBST:
    """Binary Search Tree that indexes documents by `doc_id` and supports traversals."""

    def __init__(self) -> None:
        # Root node of the binary search tree; None means the index is empty
        self.root: DocumentNode | None = None

    def is_empty(self) -> bool:
        """Checks whether the tree currently contains any documents."""
        return self.root is None

    def insert(self, doc_id: int, title: str, category: str, size_kb: int) -> bool:
        """
        Inserts a new document into the BST.

        Returns True if inserted successfully, or False if `doc_id` already exists.
        """
        new_node = DocumentNode(doc_id, title, category, size_kb)

        # If the tree is empty, the new document becomes the root node
        if self.root is None:
            self.root = new_node
            return True

        # Otherwise, delegate placement to the recursive helper starting at root
        return self._insert_recursive(self.root, new_node)

    def _insert_recursive(self, current: DocumentNode, new_node: DocumentNode) -> bool:
        """Recursively finds the proper position for `new_node` based on `doc_id`."""
        if new_node.doc_id < current.doc_id:
            # Go left for smaller IDs
            if current.left is None:
                current.left = new_node
                return True
            return self._insert_recursive(current.left, new_node)

        if new_node.doc_id > current.doc_id:
            # Go right for larger IDs
            if current.right is None:
                current.right = new_node
                return True
            return self._insert_recursive(current.right, new_node)

        # Duplicate doc_id: reject insertion to keep IDs unique
        return False

    def search(self, doc_id: int) -> DocumentNode | None:
        """Searches for a document by `doc_id` and returns its node if found."""
        return self._search_recursive(self.root, doc_id)

    def _search_recursive(self, current: DocumentNode | None, doc_id: int) -> DocumentNode | None:
        """Recursively traverses the BST following binary search ordering rules."""
        # Base case: reached a leaf child without finding a match
        if current is None:
            return None

        # Found the target document
        if doc_id == current.doc_id:
            return current

        # Search left subtree if target ID is smaller, otherwise search right subtree
        if doc_id < current.doc_id:
            return self._search_recursive(current.left, doc_id)
        return self._search_recursive(current.right, doc_id)

    def pre_order(self, node: DocumentNode | None) -> None:
        """
        Performs Pre-order traversal (Root -> Left -> Right).

        Useful for inspecting the tree structure starting from the root.
        """
        if node is not None:
            print(node)
            self.pre_order(node.left)
            self.pre_order(node.right)

    def in_order(self, node: DocumentNode | None) -> None:
        """
        Performs In-order traversal (Left -> Root -> Right).

        Produces documents sorted in ascending order by `doc_id`.
        """
        if node is not None:
            self.in_order(node.left)
            print(node)
            self.in_order(node.right)

    def post_order(self, node: DocumentNode | None) -> None:
        """
        Performs Post-order traversal (Left -> Right -> Root).

        Visits child subtrees before the parent node, useful for teardown/cleanup routines.
        """
        if node is not None:
            self.post_order(node.left)
            self.post_order(node.right)
            print(node)


def seed_sample_documents(index: DocumentIndexBST) -> None:
    """Populates the index with sample documents so traversals and search can be tested immediately."""
    sample_docs = [
        (50, "Architecture_Overview.pdf", "Engineering", 840),
        (25, "Q3_Budget_Report.xlsx", "Finance", 512),
        (75, "Vendor_Contract_2026.pdf", "Legal", 1290),
        (15, "Onboarding_Checklist.md", "HR", 128),
        (35, "API_Security_Guide.pdf", "Engineering", 640),
        (90, "Release_Notes_v2.txt", "Product", 96),
    ]
    for doc_id, title, category, size_kb in sample_docs:
        index.insert(doc_id, title, category, size_kb)


def read_int(prompt: str) -> int:
    """Safely reads an integer from terminal input, reprompting on invalid input."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def display_menu() -> None:
    """Prints the command-line menu options."""
    print("\n=== Document Index System (BST) ===")
    print("1. Add a new document")
    print("2. Search document by ID")
    print("3. List documents - In-order (sorted by ID)")
    print("4. List documents - Pre-order (Root -> Left -> Right)")
    print("5. List documents - Post-order (Left -> Right -> Root)")
    print("0. Exit")


def run_cli() -> None:
    """Runs the interactive terminal loop for managing the document index."""
    doc_index = DocumentIndexBST()
    seed_sample_documents(doc_index)

    while True:
        display_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            # Collect document metadata from the user
            doc_id = read_int("Enter document ID (integer): ")
            title = input("Enter document title: ").strip()
            category = input("Enter category: ").strip()
            size_kb = read_int("Enter file size in KB (integer): ")

            # Avoid inserting records with empty titles or categories
            if not title or not category:
                print("Title and category cannot be empty.")
                continue

            if doc_index.insert(doc_id, title, category, size_kb):
                print(f"Document with ID {doc_id} indexed successfully.")
            else:
                print(f"Error: A document with ID {doc_id} already exists.")

        elif choice == "2":
            # Look up a specific document by its ID
            doc_id = read_int("Enter document ID to search: ")
            found_node = doc_index.search(doc_id)

            if found_node is not None:
                print("Document found:")
                print(f"  ID       : {found_node.doc_id}")
                print(f"  Title    : {found_node.title}")
                print(f"  Category : {found_node.category}")
                print(f"  Size     : {found_node.size_kb} KB")
            else:
                print(f"No document found with ID {doc_id}.")

        elif choice == "3":
            # Display all documents sorted by doc_id
            if doc_index.is_empty():
                print("The document index is currently empty.")
            else:
                print("\n--- In-order Traversal (Ascending ID) ---")
                doc_index.in_order(doc_index.root)

        elif choice == "4":
            # Display documents in pre-order sequence
            if doc_index.is_empty():
                print("The document index is currently empty.")
            else:
                print("\n--- Pre-order Traversal ---")
                doc_index.pre_order(doc_index.root)

        elif choice == "5":
            # Display documents in post-order sequence
            if doc_index.is_empty():
                print("The document index is currently empty.")
            else:
                print("\n--- Post-order Traversal ---")
                doc_index.post_order(doc_index.root)

        elif choice == "0":
            # Exit the terminal loop cleanly
            print("Exiting Document Index System. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from the menu.")


if __name__ == "__main__":
    run_cli()