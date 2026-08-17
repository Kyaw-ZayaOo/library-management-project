import json 
from datetime import date, timedelta
import sys

def load_data(user_data=None):
    if user_data:
        try:
            with open('user_data.json','r') as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = []
    else: #for book data
        try:
            with open('books_data.json','r') as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = []     
    return data 

def write_data(data):
    with open('user_data.json',"w") as file:
        json.dump(data,file,indent=4)

class Books:
    def __init__(self):
        self.user = User()
        self.today = date.today()
        self.next_7th_day = self.today + timedelta(days=7)

    def borrow(self,user_id,book_name):
        books = load_data()
        books_list = [book['name'] for book in books]

        available_books = [book['name'] for book in books if book['status'].lower() in ['available', 'availabel']]
        if book_name in books_list:
            if book_name in available_books:
                for book in books:
                    if book['name'] == book_name:
                        book['status'] = "unavailable"
                        users = load_data("user_data")
                        history = {'Book name':book_name,
                                   'Author' : book['author'],
                                   'Borrowed date': self.today.strftime('%Y-%m-%d'), 
                                   'Return on': self.next_7th_day.strftime('%Y-%m-%d')} 
                        print("\n--- Borrowing Receipt ---")
                        print(history)
                        for u in users:
                            if u['id'] == user_id:
                                u['history'].append(history)
                        write_data(users)
                with open('books_data.json',"w") as file:
                    json.dump(books,file,indent=4)
            else:
                print('Currently, the book is not available.')
        else:
            print("We don't stock this book")

    def return_book(self,user_id,book_name):
        users = load_data('user_data')
        valid_id = [user['id'] for user in users]

        if user_id in valid_id:
            for user in users:
                if user['id'] == user_id:
                    book_found = False
                    for record in user['history']:
                        if record['Book name'] == book_name:
                            user['history'].remove(record)
                            book_found = True
                            break
                    
                    if book_found:
                        books = load_data()
                        for book in books:
                            if book['name'] == book_name:
                                book['status'] = 'Available'
                                with open('books_data.json',"w") as file:
                                    json.dump(books,file,indent=4)
                        write_data(users)
                        print('Successfully returned the book.')
                    else:
                        print(f"No borrowing record found for '{book_name}' under this user.")
        else:
            print('User id is invalid.')

    def add_books(self,book_name,author):
        books = load_data()
        book_data = {'name': book_name,
                     'author': author,
                     'status': 'Available'}
        books.append(book_data)
        with open('books_data.json',"w") as file:
            json.dump(books,file,indent=4)

    def display(self):
        books = load_data()
        if not books:
            print("No books found in the library database.")
            return
        print("\n--- Current Library Books ---")
        for book in books:
            for keys,values in book.items():
                print(keys, " = ", values)
            print("-" * 20)
              
class User:
    def __init__(self):
        self.data = load_data("user_data")

    def register(self,name,address,grade):
        next_id = max([d['id'] for d in self.data]) + 1 if self.data else 1001
        re_data = {'name':name,
                   'id':next_id,
                   'address':address,
                   'grade':grade,
                   'history':[]}
        self.data.append(re_data)
        write_data(self.data)
        print(f'Registered.\nName: {name}\nId: {re_data["id"]}\nGrade: {grade}')
        return next_id

    def login(self,name,id):
        success = False
        self.data = load_data("user_data")
        for d in self.data:
            if d['name'] == name and d['id'] == id:
                print('Welcome back. Log in success!') 
                success = True
                return True
        if not success:
            print('Your name or id is invalid. Please Register.') 
            return False

def main():
    user_system = User()
    book_system = Books()
    
    logged_in_user_id = None
    logged_in_user_name = None

    while True:
        if not logged_in_user_id:
            print("\n[1] Register")
            print("[2] Login")
            print("[3] Exit")
            choice = input("Select an option: ").strip()

            if choice == '1':
                name = input("Enter Name: ").strip()
                address = input("Enter Address: ").strip()
                grade = input("Enter Grade: ").strip()
                if name and address and grade:
                    logged_in_user_id = user_system.register(name, address, grade)
                    logged_in_user_name = name
                else:
                    print("All fields are required for registration.")

            elif choice == '2':
                name = input("Enter Name: ").strip()
                try:
                    uid = int(input("Enter User ID: ").strip())
                    if user_system.login(name, uid):
                        logged_in_user_id = uid
                        logged_in_user_name = name
                except ValueError:
                    print("Invalid ID format. ID must be an integer.")

            elif choice == '3':
                print("Goodbye!")
                sys.exit()
            else:
                print("Invalid choice. Try again.")
        else:
            print(f"\nLogged in as: {logged_in_user_name} (ID: {logged_in_user_id})")
            print("[1] View All Books")
            print("[2] Borrow a Book")
            print("[3] Return a Book")
            print("[4] Add a New Book to Library")
            print("[5] Logout")
            print("[6] Exit")
            
            choice = input("Select an action: ").strip()

            if choice == '1':
                book_system.display()

            elif choice == '2':
                book_name = input("Enter the name of the book to borrow: ").strip()
                if book_name:
                    book_system.borrow(logged_in_user_id, book_name)
                else:
                    print("Book name cannot be empty.")

            elif choice == '3':
                book_name = input("Enter the name of the book to return: ").strip()
                if book_name:
                    book_system.return_book(logged_in_user_id, book_name)
                else:
                    print("Book name cannot be empty.")

            elif choice == '4':
                title = input("Enter book title: ").strip()
                author = input("Enter book author: ").strip()
                if title and author:
                    book_system.add_books(title, author)
                    print(f"'{title}' added to library stock.")
                else:
                    print("Title and author are required.")

            elif choice == '5':
                print(f"Logging out {logged_in_user_name}...")
                logged_in_user_id = None
                logged_in_user_name = None

            elif choice == '6':
                print("Goodbye!")
                sys.exit()
            else:
                print("Invalid action. Try again.")

if __name__ == '__main__':
    main()
