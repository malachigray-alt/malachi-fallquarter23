# import the flask libary into this flies 
from flask import Flask, render_template

# create a new flask app named "app"
app = Flask(__name__)

reportcard = [
    {
        "name": "ethical",
        "grade": "B+",
        "research": "Disney treats all employees fairly."
    },
    {
        "name": "legal",
        "grade": "A-",
        "research": "Disney is slightly swift with the law."
    },
    {
        "name": "philanthropic",
        "grade": "A+",
        "research": "Disney has many partners."
    },
    {
        "name": "economic",
        "grade": "A+",
        "research": "Disney creates 500,000 jobs worldwide"
    }
]

# create a home page for our flask app (website)
@app.route ('/') #the route for the home page 
def index():
    return  render_template("index.html")

if __name__ == '__main__':
    app.run(debug = True)