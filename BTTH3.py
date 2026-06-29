from fastapi import FastAPI

app = FastAPI(title="Library Statistics API")

# Dữ liệu giả lập (Mock data)
books = [
    {"id": 1, "title": "Python 101", "author": "John Doe", "category": "programming", "year": 2020, "is_available": True},
    {"id": 2, "title": "Web Design", "author": "Jane Doe", "category": "web", "year": 2021, "is_available": False},
    {"id": 3, "title": "SQL Mastery", "author": "Alice", "category": "database", "year": 2019, "is_available": True},
    {"id": 4, "title": "Network Sec", "author": "Bob", "category": "network", "year": 2022, "is_available": False},
    {"id": 5, "title": "Clean Code", "author": "Robert C. Martin", "category": "programming", "year": 2008, "is_available": True},
    {"id": 6, "title": "FastAPI Basic", "author": "Nguyen Van A", "category": "web", "year": 2023, "is_available": True}
]

# API 1: Thống kê số lượng sách
@app.get("/books/statistics")
def get_book_statistics():
    total_books = len(books)
    
    # Dùng list comprehension kết hợp sum hoặc len để đếm theo điều kiện
    available_books = sum(1 for book in books if book.get("is_available") is True)
    borrowed_books = sum(1 for book in books if book.get("is_available") is False)
    
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

# API 2: Lấy danh sách thể loại sách
@app.get("/books/categories")
def get_book_categories():
    # Sử dụng Set Comprehension để tự động loại bỏ các giá trị trùng lặp
    categories_set = {book.get("category") for book in books if "category" in book}
    
    # Ép kiểu từ Set về List để trả về chuẩn JSON
    return {
        "categories": list(categories_set)
    }

# API 3: Lấy sách mới nhất
@app.get("/books/latest")
def get_latest_book():
    # Xử lý trường hợp danh sách rỗng
    if not books:
        return {"message": "No books available"}
    
    # Sử dụng hàm max() với key là lambda function để tìm object có 'year' lớn nhất
    latest_book = max(books, key=lambda book: book.get("year", 0))
    
    return latest_book