books = {}
book_ids = set()
queue = []
histry = []
link_list = []

Category = {
    "Programming": ["Python", "Java", "C", "C++"],
    "Database": ["SQL", "DBMS", "MySQL"],
    "Web Development": ["HTML", "CSS", "JavaScript"],
    "Data Science": ["Machine Learning", "Data Analytics"],
    "Computer Science": ["Operating System", "Computer Networks"],
    "Mathematics": ["Algebra", "Statistics"],
    "Artificial Intelligence": ["AI", "Deep Learning"]
}

while True:

    print("\n1. Search Book")
    print("2. Show Book IDs")
    print("3. Borrow Book")
    print("4. Show Queue")
    print("5. Search History")
    print("6. Linked List")
    print("7. Categories")
    print("8. Add New Book")
    print("9. Filter Books")
    print("10. Exit")

    choice = input("Enter your choice: ")

  
    if choice == "1":

        book_id = int(input("Enter Book ID: "))

        if book_id in books:
            print("Book Found:", books[book_id])
            histry.append(books[book_id])

        else:
            print("Book Not Found!")

  
    elif choice == "2":

        print("Book IDs Are:", book_ids)

    
    elif choice == "3":

        book_id = int(input("Enter Book ID: "))

        if book_id in books:

            queue.append(book_id)

            print("Borrowing Request Added Successfully!")
            print("Book Name:", books[book_id])

        else:
            print("Book Not Found!")

   
    elif choice == "4":

        print("\nBorrowing Requests:")

        if len(queue) == 0:
            print("No Borrowing Requests!")

        else:
            for book_id in queue:
                print("Book ID:", book_id)
                print("Book Name:", books[book_id])

 
    elif choice == "5":

        print("Search History:", histry)


    elif choice == "6":

        print(" > ".join(link_list))


    elif choice == "7":

        print("\nAvailable Book Categories:")

        for category, books_list in Category.items():

            print("\nCategory:", category)

            for book in books_list:
                print("-", book)

   
    elif choice == "8":

        new_id = int(input("Enter Book ID: "))

        if new_id in book_ids:
            print("Book Already Exists!")

        else:
            name = input("Enter Book Name: ")

            books[new_id] = name
            book_ids.add(new_id)
            link_list.append(name)

            print("Book Added Successfully!")

   
    elif choice == "9":

        print("\n1. All Book Names")
        print("2. All Book IDs")

        f = input("Enter your choice: ")

        if f == "1":

            print("\nAll Book Names:")

            for name in books.values():
                print(name)

        elif f == "2":

            print("\nAll Book IDs:")

            for book_id in books.keys():
                print(book_id)

        else:
            print("Invalid Choice")

  
    elif choice == "10":

        print("Exiting...")
        break

    else:

        print("Invalid Choice")

