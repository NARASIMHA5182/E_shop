from flask import Flask

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return "Welcome to Shop!"


# Login Page
@app.route("/login")
def login():
    return "Login coming soon!"


# Products Page
@app.route("/products")
def products():
    return "Products coming soon!"


# Cart Page
@app.route("/cart")
def cart():
    return "Cart coming soon!"


# Run Flask Application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
