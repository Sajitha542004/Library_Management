import json
import datetime
BOOKS_FILE = 'books.json'
MEMBERS_FILE = 'members.json'
TRANSACTIONS_FILE = 'transactions.json'
def load_data(file):
    try:
        with open(file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
def save_data(file, data):
    with open(file, 'w') as f:
        json.dump(data, f, indent=4)
def add_book():
    books = load_data(BOOKS_FILE)
    book_id = input("Enter Book ID: ")
    if any(b['id'] == book_id for b in books):
        print("Book ID already exists!")
        return
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    books.append({'id': book_id, 'title': title, 'author': author, 'available': True})
    save_data(BOOKS_FILE, books)
    print("Book added!")
def search_book():
    books = load_data(BOOKS_FILE)
    query = input("Search by ID, Title, or Author: ").lower()
    results = [b for b in books if query in b['id'].lower() or query in b['title'].lower() or query in b['author'].lower()]
    print("Results:", results)
def add_member():
    members = load_data(MEMBERS_FILE)
    member_id = input("Enter Member ID: ")
    if any(m['id'] == member_id for m in members):
        print("Member ID already exists!")
        return
    name = input("Enter Name: ")
    members.append({'id': member_id, 'name': name, 'books_issued': []})
    save_data(MEMBERS_FILE, members)
    print("Member added!")
def issue_book():
    books = load_data(BOOKS_FILE)
    members = load_data(MEMBERS_FILE)
    transactions = load_data(TRANSACTIONS_FILE)
    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")
    book = next((b for b in books if b['id'] == book_id and b['available']), None)
    member = next((m for m in members if m['id'] == member_id), None)
    if not book:
        print("Book unavailable!")
        return
    if not member:
        print("Member not found!")
        return
    if len(member['books_issued']) >= 3:
        print("Limit reached (3 books max)")
        return
    book['available'] = False
    member['books_issued'].append(book_id)
    transactions.append({
        'book_id': book_id,
        'member_id': member_id,
        'issue_date': datetime.datetime.now().strftime("%Y-%m-%d"),
        'return_date': None
    })
    save_data(BOOKS_FILE, books)
    save_data(MEMBERS_FILE, members)
    save_data(TRANSACTIONS_FILE, transactions)
    print("Book issued!")
def return_book():
    books = load_data(BOOKS_FILE)
    members = load_data(MEMBERS_FILE)
    transactions = load_data(TRANSACTIONS_FILE)
    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")
    book = next((b for b in books if b['id'] == book_id), None)
    member = next((m for m in members if m['id'] == member_id), None)
    transaction = next((t for t in transactions if t['book_id'] == book_id and t['member_id'] == member_id and not t['return_date']), None)
    if not transaction:
        print("No active issue found!")
        return
    issue_date = datetime.datetime.strptime(transaction['issue_date'], "%Y-%m-%d")
    return_date = datetime.datetime.now()
    days = (return_date - issue_date).days
    fine = max(0, (days - 7) * 5)
    book['available'] = True
    transaction['return_date'] = return_date.strftime("%Y-%m-%d")
    save_data(BOOKS_FILE, books)
    save_data(MEMBERS_FILE, members)
    save_data(TRANSACTIONS_FILE, transactions)
    print(f"Book returned! Fine: ₹{fine}")
def main():
    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Add Member")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")
        choice = input("Choose option: ")
        if choice == '1':
            add_book()
        elif choice == '2':
            search_book()
        elif choice == '3':
            add_member()
        elif choice == '4':
            issue_book()
        elif choice == '5':
            return_book()
        elif choice == '6':
            break
        else:
            print("Invalid choice!")
if __name__ == "__main__":
    main()