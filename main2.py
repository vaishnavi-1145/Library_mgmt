# Data Structures

books = {}
book_ids = set()
borrow_requests = deque()
search_history = []
categories = {}




def add_book():
    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID cannot be empty!")
        return

    if book_id in book_ids:
        print("Book ID already exists!")
        return

    title = input("Enter Book Name: ").strip()
    author = input("Enter Author Name: ").strip()
    category = input("Enter Category: ").strip()

    if not title or not author or not category:
        print("All book details are required!")
        return

    books[book_id] = {
        "title": title,
        "author": author,
        "category": category,
        "available": True
    }

    book_ids.add(book_id)

    if category not in categories:
        categories[category] = []

    categories[category].append(book_id)

    print("Book added successfully!")




def display_books():
    if not books:
        print("No books available!")
        return

    for book_id, book in books.items():
        status = "Available" if book["available"] else "Borrowed"

        print("\nBook ID:", book_id)
        print("Book Name:", book["title"])
        print("Author Name:", book["author"])
        print("Category:", book["category"])
        print("Status:", status)




def search_book():
    book_id = input("Enter Book ID: ").strip()

    if book_id in books:
        book = books[book_id]

        print("\nBook Found!")
        print("Book ID:", book_id)
        print("Book Name:", book["title"])
        print("Author Name:", book["author"])
        print("Category:", book["category"])

        status = "Available" if book["available"] else "Borrowed"
        print("Status:", status)

        search_history.append(book_id)

    else:
        print("Book not found!")




def add_borrow_request():
    book_id = input("Enter Book ID: ").strip()

    if book_id not in books:
        print("Book not found!")
        return

    if not books[book_id]["available"]:
        print("Book is not available!")
        return

    if book_id in borrow_requests:
        print("Request already exists!")
        return

    borrow_requests.append(book_id)

    print("Borrowing request added successfully!")



def process_borrow_request():
    if not borrow_requests:
        print("No borrowing requests!")
        return

    book_id = borrow_requests.popleft()

    if books[book_id]["available"]:
        books[book_id]["available"] = False

        print("Book borrowed successfully!")
        print("Book:", books[book_id]["title"])
        print("Author:", books[book_id]["author"])

    else:
        print("Book is not available!")


# ==========================================
# 6. VIEW BORROWING REQUESTS
# ==========================================

def view_borrow_requests():
    if not borrow_requests:
        print("No pending requests!")
        return

    print("\nPending Borrowing Requests:")

    for book_id in borrow_requests:
        print(
            book_id, "-",
            books[book_id]["title"], "-",
            books[book_id]["author"]
        )


# ==========================================
# 7. VIEW SEARCH HISTORY
# ==========================================

def view_search_history():
    if not search_history:
        print("No search history!")
        return

    print("\nSearch History:")

    for book_id in reversed(search_history):
        print(
            book_id, "-",
            books[book_id]["title"], "-",
            books[book_id]["author"]
        )


# ==========================================
# 8. GO BACK TO PREVIOUS SEARCH
# ==========================================

def previous_search():
    if len(search_history) < 2:
        print("No previous search available!")
        return

    search_history.pop()

    book_id = search_history[-1]
    book = books[book_id]

    print("\nPrevious Search:")
    print("Book ID:", book_id)
    print("Book Name:", book["title"])
    print("Author Name:", book["author"])


# ==========================================
# 9. DISPLAY BOOKS USING LINKED LIST
# ==========================================

class Node:

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def append(self, book_id, title, author):

        new_node = Node(book_id, title, author)

        if self.head is None:
            self.head = new_node

        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_node

    def display(self):

        temp = self.head

        if temp is None:
            print("No books available!")
            return

        while temp is not None:

            print(
                temp.book_id, "-",
                temp.title, "-",
                temp.author
            )

            temp = temp.next


def display_linked_list():

    linked_list = LinkedList()

    for book_id, book in books.items():

        linked_list.append(
            book_id,
            book["title"],
            book["author"]
        )

    print("\nBooks Using Linked List:")
    linked_list.display()


# ==========================================
# 10. DISPLAY BOOKS BY CATEGORY
# ==========================================

def display_categories():

    if not categories:
        print("No categories available!")
        return

    print("\nLibrary Categories:")

    for category, book_list in categories.items():

        print("\nCategory:", category)

        for book_id in book_list:

            book = books[book_id]

            print(
                "-", book["title"],
                "| Author:", book["author"]
            )


# ==========================================
# 11. PERFORMANCE TEST - 10000 BOOKS
# ==========================================

def performance_test():

    test_books = {}

    for i in range(10000):

        book_id = "BK" + str(i)

        test_books[book_id] = "Book " + str(i)

    search_id = "BK9999"

    # Dictionary Search

    start = time.perf_counter()

    for i in range(1000):
        result = test_books.get(search_id)

    dictionary_time = time.perf_counter() - start

    # Linear Search

    start = time.perf_counter()

    for i in range(1000):

        result = None

        for key, value in test_books.items():

            if key == search_id:
                result = value
                break

    linear_time = time.perf_counter() - start

    print("\nPerformance Test Results")
    print("Total Records:", len(test_books))
    print("Search Book ID:", search_id)
    print("Book Found:", result)

    print("Dictionary Search Time:",
          dictionary_time, "seconds")

    print("Linear Search Time:",
          linear_time, "seconds")


# ==========================================
# 12. MAIN MENU
# ==========================================

while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")

    print("1. Add Book")
    print("2. Display All Books")
    print("3. Search Book")
    print("4. Add Borrowing Request")
    print("5. Process Borrowing Request")
    print("6. View Borrowing Requests")
    print("7. View Search History")
    print("8. Go Back to Previous Search")
    print("9. Display Books Using Linked List")
    print("10. Display Books by Category")
    print("11. Test 10,000 Book Records")
    print("12. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        add_borrow_request()

    elif choice == "5":
        process_borrow_request()

    elif choice == "6":
        view_borrow_requests()

    elif choice == "7":
        view_search_history()

    elif choice == "8":
        previous_search()

    elif choice == "9":
        display_linked_list()

    elif choice == "10":
        display_categories()

    elif choice == "11":
        performance_test()

    elif choice == "12":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")