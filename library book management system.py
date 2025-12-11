class Library:
        def __init__(self,title,author):
            self.title = title
            self.author = author
            self.service = True

        def display_info(self):
            if self.service == True:
                print("available")
            else:
                print("unavailable")

            print(f"Title: {self.title},Author:by {self.author}")

books = []

while True:

    print("welcome to the library")
    print("1.Add a book")
    print("2.display all the books")
    print("3.borrow a book")
    print("4.withdraw a book")
    print("5.exit ")

    choice = int(input ("enter your choice: "))

    if choice == 1:
        title = input ("enter the book title: ")
        author = input("enter the book author: ")
        book = Library(title,author)
        books.append(book)
        print(f"{title} by {author} is successfully added to the library ")

    elif choice == 2:
        if not books:
            print("library is out of books")
        else:
            for b in books:
                b.display_info()

    elif choice == 3:
            search_title = input("enter the book title to borrow: ")
            found = False
            for b in books:
                if b.title.lower() == search_title:
                    found = True
                    if b.service :
                        b.service = False
                        print("you have successfully borrowed the book")

                    else:
                        print("book not found")
                        break

    elif choice == 4:
            search_title = input("enter the book title to withdraw: ")
            found = False
            for b in books:
                if b.title.lower() == search_title:
                    found = True
                    b.service = True
                    print("you have successfully withdrawn the book")

                else:
                    print("book not found")
                    break

    elif choice == 5 :
            print("bye bye")
            print("have a nice day")
            break

    else :



            print("invalid choice")







