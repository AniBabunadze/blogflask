from flask import Flask, jsonify


app = Flask(__name__)
#mtavari
@app.route('/')
def index():
    return f"<h1>Hello World!</h1>"

#gamravleba
@app.route('/multi/<int:a>/<int:b>/<int:c>/<int:d>')
def multi(a, b, c, d):
    return f"<h3>{a} * {b} * {c} *{d} toia {a * b * c * d}</h3>"


#json-a
@app.route('/api/user/<int:id>')
def api_user(id):
    user = {"id": id, "name": f"User{id}"}
    return jsonify(user)


@app.route('/api/products')
def get_products():
    products = [
        {"id": 1, "name": "jolo", "price": 2.5},
        {"id": 2, "name": "marwyvi", "price": 3.0},
        {"id": 3, "name": "mocvi", "price": 2.8}
    ]
    return jsonify(products)

#mivesalmot
@app.route('/gamarjoba/<user>')
def gamarjoba(user):
    return f"<h2> gamarjoba, {user} </h2>"

#erori
@app.errorhandler(404)
def page_not_found(e):
    return f"<h1> araswori gverdia </h1>"

print(app.url_map)

if __name__ == '__main__':
    app.run(debug=True)

