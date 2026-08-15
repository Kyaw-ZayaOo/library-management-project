from datetime import datetime

class Books:
    # Pass the database dict into the instance so state persists across logins
    def __init__(self, member, catalog_data):
        self.member = member
        self.books = catalog_data
        self.book_category = [
            "Fantasy", "Science Fiction", "Mystery", "Romance", "Thriller",
            "Historical Fiction", "Biography", "Autobiography", "History",
            "Self-Help", "True Crime", "Cookbooks"
        ]

    def category_finder(self, name):
        for cat in self.books:
            if name in self.books[cat]:
                return cat
        return None

    def return_book(self):
        book = input("Enter book name to return: ").title()
        category = self.category_finder(book)

        if category:
            if not self.books[category][book]['Status']:
                self.books[category][book]['Status'] = True
                print(f"Successfully returned: '{book}'")
            else:
                print(f"You did not borrow this book: {book}")
        else:
            print(f"'{book}' is not a valid library book. Check the spelling.")

    def giving_id(self, category):
        # Generates unique tracking ID based on index and item count
        return f"{self.book_category.index(category)}{len(self.books[category])}"

    def add(self):
        if self.member != 'librarian':
            print('Access Denied: Only Librarians can add books.')
            return

        while True:
            while True:
                name = input('Name of the book: ').title().strip()
                if not name:
                    print('Title cannot be empty.')
                else:
                    break
            while True:
                author = input('Author: ').title().strip()
                if not author:
                    print('Author cannot be empty.')
                else:
                    break
            while True:
                year = input("Year: ")
                if year.isdigit():
                    year = int(year)
                    if year > datetime.now().year:
                        print('Year cannot be in the future.')
                    else:
                        break
                else:
                    print('Year must be a valid integer.')

            while True:
                category = input('Category: ').title().strip()
                if category in self.book_category:
                    break
                print('\nCategory is not valid. Choose from the list below:')
                for idx, cat in enumerate(self.book_category, 1):
                    print(f"{idx}. {cat}")

            self.books[category][name] = {
                "ID": self.giving_id(category),
                "Author": author,
                "Year": year,
                "Status": True
            }
            print(f"Book '{name}' successfully added to {category}!")

            if input('Continue to add books? (y/n): ').lower() != 'y':
                break

    def borrow(self):
        borrow_book = input('Enter book name to borrow: ').title()
        category = self.category_finder(borrow_book)

        if category:
            book_item = self.books[category][borrow_book]
            if book_item['Status']:
                book_item['Status'] = False  # Set status to borrowed
                print(f"\nYou borrowed: {borrow_book}\n--- Book Specifications ---")
                for key, val in book_item.items():
                    print(f"{key}: {val}")
            else:
                print("Sorry, this book is currently checked out.")
        else:
            print("We do not stock this book.")

    def display(self):
        print("\n================ LIBRARY CATALOG ================")
        has_books = False
        for cate, items in self.books.items():
            for name, details in items.items():
                has_books = True
                status_str = "Available" if details['Status'] else "Borrowed"
                print(f"Category: {cate} | Title: {name} | Author: {details['Author']} | Status: {status_str}")
        if not has_books:
            print("The library catalog is currently empty.")
        print("=================================================")

class Member:
    title_list = {'Teacher': 'Gold', 'Student': 'Silver', 'Librarian': 'librarian'}
    valid_ids = [234, 567, 888, 123]

    def __init__(self):
        self.member = None
        self.title = None
        self.Id = None

    def login(self, global_catalog):
        self.name = input('Your name: ').title().strip()

        # Prevent string crash on ID input
        id_input = input('Your ID: ')
        if not id_input.isdigit():
            print("Invalid ID format. Must be numeric.")
            return
        self.Id = int(id_input)

        self.title = input('Your title (Teacher/Student/Librarian): ').strip().capitalize()

        if self.title in Member.title_list and self.Id in Member.valid_ids:
            self.member = Member.title_list[self.title]
            # Link our live catalog database reference right here
            book_system = Books(self.member, global_catalog)

            while True:
                print("\nChoose an action:\n1. See books\n2. Borrow books\n3. Return books\n4. Add books\n5. Logout")
                choose = input("Enter choice (1-5): ")

                if choose == '1':
                    book_system.display()
                elif choose == '2':
                    book_system.borrow()
                elif choose == '3':
                    book_system.return_book()
                elif choose == '4':
                    book_system.add()
                elif choose == '5':
                    print("Logging out safely.")
                    break
                else:
                    print('Invalid option. Please choose between 1 and 5.')
        else:
            print('Your title or ID is invalid!Please check your ID or title.')

def main():
    # Global database storage instance that persists as long as program runs
    global_library_catalog = {
        'Fantasy': {'Romance': {'ID': '00', 'Author': 'Kyaw Zaya Oo', 'Year': 2026, 'Status': True}},
        "Science Fiction": {'Interstellar': {'ID': '10', 'Author': 'Kyaw', 'Year': 2026, 'Status': True}},
        "Mystery": {}, "Romance": {}, "Thriller": {}, "Historical Fiction": {},
        "Biography": {}, "Autobiography": {}, "History": {}, "Self-Help": {},
        "True Crime": {}, "Cookbooks": {}
    }

    member_system = Member()
    # Program running loop
    while True:
        member_system.login(global_library_catalog)
        if input("\nExit completely? (y/n): ").lower() == 'y':
            break

if __name__ == '__main__':
    main()
