from flask import Flask
from uuid import UUID

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello flask"


@app.route("/about")
def abount():
    return "Hello About"

@app.route("/users/<name>/<course>")
def user(name,course):
    return f"my name is {name} and course is {course}"

@app.route("/convetor/<uuid:id>")
def convertor(id):
    return str(id)
         

if __name__ =="__main__":
    app.run(debug=True)

