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
    return  render_template("index.html", pillars = reportcard)

@app.route ('/ethical') #the route for the home page 
def ethical():
    for pillar in reportcard:
        if pillar["name"]=="ethical":
            return  render_template("ethical.html", pillar=pillar)

@app.route ('/philantropy') #the route for the home page 
def philanthropy():
    for pillar in reportcard:
        if pillar["name"] == "philanthropic":
            return  render_template("philanthropic.html", pillar=pillar)

@app.route ('/econmic') #the route for the home page 
def economic():
    for pillar in reportcard:
        if pillar ["name"] == "economic":
            return  render_template("economic.html", pillar=pillar)

@app.route ('/legal') #the route for the home page 
def legal():
    for pillar in reportcard:
        if pillar["name"] == "legal":
            return  render_template("legal.html", pillar=pillar)




if __name__ == '__main__':
    app.run(debug = True)