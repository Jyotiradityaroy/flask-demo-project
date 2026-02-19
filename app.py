from flask import Flask

app = Flask(__name__)



@app.route("/")
def home():
    return "Welcome to Online Library Management System"

@app.route("/about")
def about():
    return "This is a demo Flask project for library management."


@app.route("/books")
def books():
    return "Here you can see all available books."


@app.route("/add")
def add_book():
    return "Add a new book here."



@app.route("/issue")
def issue_book():
    return "Issue a book to a student."


@app.route("/return")
def return_book():
    return "Return issued books here."


@app.route("/contact")
def contact():
    return "Contact us at: library@email.com"


if __name__ == "__main__":
    app.run(debug=True)
