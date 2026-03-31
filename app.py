from flask import Flask, jsonify, render_template

app = Flask(__name__)

products = [
    # SHOES
    {"id":1,"name":"Nike Air Max","price":4999,
     "image":"https://images.pexels.com/photos/1598505/pexels-photo-1598505.jpeg",
     "category":"Shoes"},

    {"id":2,"name":"Adidas Ultraboost","price":5999,
     "image":"https://images.pexels.com/photos/19090/pexels-photo.jpg",
     "category":"Shoes"},

    {"id":3,"name":"Puma RS-X","price":3999,
     "image":"https://images.pexels.com/photos/2529148/pexels-photo-2529148.jpeg",
     "category":"Shoes"},

    # MOBILES
    {"id":4,"name":"iPhone 14","price":79999,"image":"https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=500","category":"Mobile"},

    {"id":5,"name":"Samsung Galaxy S23","price":69999,
     "image":"https://images.pexels.com/photos/607812/pexels-photo-607812.jpeg",
"category":"Mobile"},

    {"id":6,"name":"OnePlus 11","price":59999,
     "image":"https://images.pexels.com/photos/1092644/pexels-photo-1092644.jpeg",
     "category":"Mobile"},

    # ELECTRONICS
    {"id":7,"name":"Laptop","price":55000,
     "image":"https://images.pexels.com/photos/18105/pexels-photo.jpg",
     "category":"Electronics"},

    {"id":8,"name":"Headphones","price":2999,
     "image":"https://images.pexels.com/photos/3394650/pexels-photo-3394650.jpeg",
     "category":"Electronics"},

    {"id":9,"name":"Smart Watch","price":4999,
     "image":"https://images.pexels.com/photos/437037/pexels-photo-437037.jpeg",
     "category":"Electronics"}
]

@app.route('/')
def home():
    return render_template("index.html", products=products)

@app.route('/recommend')
def recommend():
    return jsonify(products[::-1])

if __name__ == "__main__":
    app.run(debug=True)