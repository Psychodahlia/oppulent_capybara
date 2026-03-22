#This program allows the user to modify the books.txt file.
#Users create a new Book object and save it to a file. 
#By Gwen Murtha

from book_class import Book, Children

def main():
    another = 'y'

    # Open the book.txt file in append mode.
    book_file = open('my_reading_list.txt', 'a')
    
    while another == 'y' or another == 'Y':
        print()
        print("Let's add another book to the reading list!")
        book_name = input("Enter the name of a book to add to your reading list: ")
        author_name = input("Now enter the name of the author: ")
        genre_type = input("Enter the genre: ")
        pages_num = int(input("How many pages is the book? "))  
        price_pt = float(input("How much did you pay for your book? "))
        
        book = Book(book_name, author_name, genre_type, pages_num, price_pt)
    
        book_file.write(f"Book: {book.get_name()} by {book.get_author()}, Genre: {book.get_genre()}, Pages: {book.get_pages()}, Price: ${book.get_price()}\n")
        
        print('Do you want to add another record?')
        another = input('Y = yes, anything else = no: ')
    
    book_file.close()
    print('Congratulations, you have added another book to your never-ending reading list.') 

# Call the main function.
if __name__ == '__main__':
    main()