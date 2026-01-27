#Library Management System

#Library class to manage books
# displayBooks()
# issueBook()
# returnBook()
# donateBook()

# Student class -
# requestBook()
# returnBook()
# donateBook()


class Library:
    def __init__(self , listOfBooks):
        self.allbooks = listOfBooks          #self.allbooks =['python','cse']

    def displayBook(self):
        print(f"\nNo. of books avaiable = {len(self.allbooks)} \nAll books available in the library are :\n")
        for book in self.allbooks:
            print(f"\t{book}\n")
        print("\n")

    def issueBook(self , bookname , studentname):
        if bookname not in self.allbooks:   #if "python" not in ["a","b"]
            print(f"{bookname} is not available or issued to someone else")
        else :
            trackbooks.append({studentname: bookname})    #trackbooks = [{"Ananya":"A"}]
            print(f"{bookname} is issued to {studentname}")
            self.allbooks.remove(bookname)

    def returnBook(self,bookname):
        print(f"{bookname} is returned.Thank you , visit us again")
        self.allbooks.append(bookname)


    def donateBook(self, bookname):
        print("Book Donated . Thank you so much")
        self.allbooks.append(bookname)


class Student:
    def requestBook(self):
        print("So, You want to borror a book")
        self.book = input("Enter the name of the book: ")
        return self.book

    def returnBook(self):
        print("So, You want to return a book")
        name = input("Enter your name: ")    #Ananya
        self.book = input("Enter the name of the book: ")    #Programming in Python
        if {name:self.book} in trackbooks:
            trackbooks.remove({name:self.book})
        return self.book

    def donateBook(self):
        print("It's good that you decided to donate a book!")
        self.book = input("Enter the name of the book:")
        return self.book


if __name__ == "__main__":
    CentralLibrary = Library(["Programming in Python", "Learn Data Science", "Rich Dad Poor Dad" , "CyberSecurity ","The Giver"])
    student_A = Student()
    trackbooks =[]
    print("*********************Welcome to the Central Library**************")
    print("""Choose what action you want to perform :\n\t 1. List all books \n\t 2. Borrow a book \n\t 3. Return a book \n\t 4. Donate book \n\t 5. Track Book \n\t 6. Exit\n""")

    # 1. List all books
    # 2. Borrow a book
    # 3. Return a book
    # 4. Donate a book
    # 5. Track book  ----- for librarian
    # 6. Exit


    while(True):
        user_choice = int(input("Enter your choice {1-6}: "))
        if user_choice == 1:
            CentralLibrary.displayBook()

        elif user_choice == 2:
            studentname = input("Enter your name: ")
            CentralLibrary.issueBook(student_A.requestBook(), studentname)

        elif user_choice == 3:
            CentralLibrary.returnBook(student_A.returnBook())

        elif user_choice == 4:
            CentralLibrary.donateBook(student_A.donateBook())

        elif user_choice == 5:
            if len(trackbooks) == 0:
                print("No book is issued")
            #else:
            for data in trackbooks :
                for key , value in data.items():
                    student_name = key
                    book_name = value
                    print(f"{book_name} is issued by student {student_name}")

        elif user_choice == 6:
            print("Thank you for visiting Central Library")
            exit()