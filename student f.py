from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Flask Running"

@app.route('/student')
def student():

    data = {
        "name":"Ram",
        "age":20,
        "marks":85
    }

    return jsonify(data)

app.run(debug=True)