# Document Index System (BST)

A command-line document indexing application built in Python using a **Binary Search Tree (BST)**. Each node stores document metadata keyed by a unique integer `doc_id`, supporting insertion, lookup, metadata updates, deletion, and classic depth-first traversals.

## Features

- **Unique Document Indexing (`insert`)**: Stores documents with `doc_id`, `title`, `category`, and `size_kb`, rejecting duplicate `doc_id` values to preserve BST ordering.
- **Lookup by ID (`search`)**: Recursively searches for a document by its `doc_id` and displays its metadata.
- **Metadata Editing (`update_document`)**: Updates `title`, `category`, and/or `size_kb` for an existing document while keeping `doc_id` immutable so the tree structure remains valid.
- **BST Node Deletion (`delete`)**: Removes a document by `doc_id` while handling all three standard BST cases:
  - Leaf node (no children)
  - Node with a single child
  - Node with two children (replaced by the **in-order successor**, i.e., the minimum `doc_id` in the right subtree)
- **Tree Traversals**:
  - **In-order** (`Left -> Root -> Right`): Lists documents in ascending order by `doc_id`.
  - **Pre-order** (`Root -> Left -> Right`): Visits nodes starting from the root down each branch.
  - **Post-order** (`Left -> Right -> Root`): Visits child subtrees before the parent node.
- **Interactive CLI**: Terminal menu with input validation and pre-seeded sample documents for immediate testing.

## Project Structure

```text
document-index-bst/
├── document_index.py
└── README.md


How to Run
Ensure you have Python 3 installed.

Clone the repository and enter the project directory:

Bash
git clone [https://github.com/Carol1904/document-index-bst.git](https://github.com/Carol1904/document-index-bst.git)
cd document-index-bst
Run the application:

Bash
python document_index.py
CLI Menu Options
Plaintext
=== Document Index System (BST) ===
1. Add a new document
2. Search document by ID
3. Edit document by ID
4. Delete document by ID
5. List documents - In-order (sorted by ID)
6. List documents - Pre-order (Root -> Left -> Right)
7. List documents - Post-order (Left -> Right -> Root)
0. Exit
