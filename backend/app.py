from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Book Model
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    isbn = db.Column(db.String(50))
    title = db.Column(db.String(200))
    author = db.Column(db.String(200))
    price = db.Column(db.Float)
    quantity = db.Column(db.Integer)

    def to_dict(self):
        return {
            "id": self.id,
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "price": self.price,
            "quantity": self.quantity
        }

# Initialize DB
with app.app_context():
    db.create_all()

# ROUTE: Get all books
@app.route('/books', methods=['GET'])
def get_books():
    books = Book.query.all()
    return jsonify([b.to_dict() for b in books])

# ROUTE: Add a book
@app.route('/books', methods=['POST'])
def add_book():
    data = request.json
    new_book = Book(
        isbn=data['isbn'],
        title=data['title'],
        author=data['author'],
        price=data['price'],
        quantity=data['quantity']
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify(new_book.to_dict())

# ROUTE: Update a book
@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = Book.query.get_or_404(id)
    data = request.json

    book.isbn = data['isbn']
    book.title = data['title']
    book.author = data['author']
    book.price = data['price']
    book.quantity = data['quantity']

    db.session.commit()
    return jsonify(book.to_dict())

# ROUTE: Delete a book
@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    book = Book.query.get_or_404(id)
    db.session.delete(book)
    db.session.commit()
    return jsonify({"message": "Book deleted successfully"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
@app.route('/')
def home():
    return "Backend is running correctly!"
