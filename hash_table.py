"""Custom Hash Table Contact Management System (`hash_table.py`)."""


class Contact:
    """Stores a contact's name and phone number."""

    def __init__(self, name, number):
        self.name = name
        self.number = number

    def __str__(self):
        return f"{self.name}: {self.number}"


class Node:
    """Linked-list node storing a key, Contact value, and next-node pointer."""

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    """Custom hash table using an array of linked lists (separate chaining)."""

    def __init__(self, size=10):
        if size <= 0:
            raise ValueError("HashTable size must be a positive integer.")
        self.size = size
        self.data = [None] * self.size

    def hash_function(self, key):
        """Convert a string key into an array index in range [0, size - 1]."""
        total = 0
        for index, ch in enumerate(str(key)):
            total += ord(ch) * (index + 1)
        return total % self.size

    def insert(self, key, value):
        """Insert a Contact or update the number if `key` already exists."""
        index = self.hash_function(key)
        contact = Contact(key, value)
        current = self.data[index]

        if current is None:
            self.data[index] = Node(key, contact)
            return

        while current is not None:
            if current.key == key:
                current.value.number = value
                return
            if current.next is None:
                break
            current = current.next

        current.next = Node(key, contact)

    def search(self, key):
        """Return the matching Contact object for `key`, or None if not found."""
        index = self.hash_function(key)
        current = self.data[index]

        while current is not None:
            if current.key == key:
                return current.value
            current = current.next

        return None

    def print_table(self):
        """Display each bucket index and any chained contacts."""
        for i in range(self.size):
            current = self.data[i]
            if current is None:
                print(f"Index {i}: Empty")
            else:
                chain_items = []
                while current is not None:
                    chain_items.append(f"- {current.value}")
                    current = current.next
                print(f"Index {i}: " + " ".join(chain_items))


if __name__ == "__main__":
    # Step 2 & 3 checks: Contact and Node
    contact_1 = Contact("Riley", "123-456-7890")
    print(contact_1)  # Riley: 123-456-7890

    node_1 = Node(contact_1.name, contact_1)
    print(node_1.key)   # Riley
    print(node_1.value) # Riley: 123-456-7890
    print(node_1.next)  # None

    # Step 5 checks: Empty table, insertions, search
    table = HashTable(10)
    print("\nInitial Empty Table:")
    table.print_table()

    table.insert("John", "909-876-1234")
    table.insert("Rebecca", "111-555-0002")
    print("\nAfter Inserting John and Rebecca:")
    table.print_table()

    contact = table.search("John")
    print("\nSearch result:", contact)

    # Step 6 Edge Case #1: Hash collisions mapping to the same bucket index
    amy_index = table.hash_function("Amy")
    colliding_contact = None
    for candidate in ["May", "Zoe", "Liam", "Noah", "Mia", "Ava", "Leo", "Sam", "Eli"]:
        if table.hash_function(candidate) == amy_index:
            colliding_contact = candidate
            break
    if colliding_contact is None:
        idx = 0
        while True:
            candidate = f"Contact{idx}"
            if table.hash_function(candidate) == amy_index:
                colliding_contact = candidate
                break
            idx += 1

    table.insert("Amy", "111-222-3333")
    table.insert(colliding_contact, "222-333-1111")
    print(f"\nAfter Collision Insert ('Amy' & '{colliding_contact}' at index {amy_index}):")
    table.print_table()

    # Step 6 Edge Case #2: Duplicate key updates existing contact's number
    table.insert("Rebecca", "999-444-9999")
    print("\nAfter Updating Rebecca's Number:")
    table.print_table()

    # Step 6 Edge Case #3: Searching for a contact not in the table
    print("\nSearch for missing contact ('Chris'):", table.search("Chris"))


"""
Design Memo (241 words):
A hash table is well suited for fast contact lookups because a hash function
converts a contact's name directly into an array index, allowing lookups to
jump straight to a single bucket instead of scanning every entry sequentially.
When load factor stays low and keys distribute evenly, insertion and search run
in O(1) average time, making contact retrieval feel instantaneous even as a
phonebook grows to hundreds or thousands of entries without relying on Python's
built-in dict.

To handle collisions cleanly, this implementation uses separate chaining with
singly linked lists stored inside each array slot. When two different contact
names hash to the same index, the new Node is appended to that bucket's linked
list so existing contacts remain intact. When insert() is called with a name
that already exists in the chain, it updates that Contact object's phone number
in place rather than creating a duplicate entry, and search() walks only the
nodes in the matching bucket.

Software engineers often choose a hash table over a list when fast key-based
lookups, updates, or membership checks are frequent and linear O(n) scanning
would become a bottleneck. Compared to a tree, a hash table is typically
preferred when exact-key retrieval speed is the main goal and entries do not
need to stay sorted or support range and ordered traversal queries. By pairing a
fixed-size array with linked-list chaining, the structure stays compact for
memory-constrained devices while remaining straightforward to inspect and
maintain.
"""
