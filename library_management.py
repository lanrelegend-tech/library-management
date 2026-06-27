books = {}


def add_book():
    book_name = input("enter book name: ")
    copies = int(input("enter number of copies: "))

    if book_name in books:
        total = books[book_name] + copies

        if total > 5:
            print("can only add 5 books")
        else:
            books[book_name] = total
            print("book updated")

    else:
        if copies > 5:
            print("can only add 5 books")
        else:
            books[book_name] = copies
            print("book added")

def borrow_book():
    book_name = input("enter book name: ")
    copies = int(input("enter number of copies: "))
    if book_name in books:
        total = books[book_name] - copies
        if copies > books[book_name]:
            print("not enough copies available")
        else:
            books[book_name] = total

            if books[book_name] == 0:
                del books[book_name]
                print("book borrowed and removed from library")
            else:
                print("book borrowed")
    else:
        print("sorry we do not have this book right now")


def return_books():
    book_name = input("enter book name: ")
    copies = int(input("enter number of copies: "))     
    if book_name in books:
        total = books[book_name] + copies
        if total > 5:
            print("not enough space")
        else:
            books[book_name] = total
            print("book returned")
    else:
        print("sorry we do not have this book right now")

def search_books():
    book_name = input("enter book name: ")
    if book_name in books:
        copies = books[book_name]
        print(f"we have {copies} copies of {book_name}")
    else :
        print ("sorry we do not have this book right now ")    



while True:
    print("Choose from the menu below ")
    print("1. add books")
    print("2. borrow books")
    print("3. return books")
    print("4. search books")
    print("5. exit")

    choice =input("Enter your choice: " )
    if choice == "1":
     add_book()
    elif choice == "2":
     borrow_book() 
    elif choice =="3":
      return_books()  
    elif choice == "4":
      search_books()

    elif choice =="5":
        break
    else :
        print("invalid choice")             