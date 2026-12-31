# A librarian counts the books returned during the day. Write a program that meets these
# requirements:
# 1. Keep asking for the number of books in each return using the prompt Books: (whole
# numbers).
# 2. Stop asking when 0 is typed.
# 3. Keep a running total of the books.
# 4. After the loop, output Total books: followed by the total.
total_books = 0
book_return_value=int(input("Books:"))
total_books += book_return_value
while book_return_value > 0 :
    book_return_value=int(input("Books:"))
    total_books += book_return_value

print(f"Total_books:{total_books}")

 

