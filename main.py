from flask import Flask, render_template, url_for, flash, request, session, redirect
from ques import create
from timeit import default_timer as timer
import os

app = Flask(__name__)
app.secret_key = os.urandom(16) # Generate a random secret key

# global clock

@app.route("/")
def load():

    session["q"] = None
    session["start"] = 0
    session["end"] = 0

    return redirect(url_for("index"))



@app.route('/main')
def index():
    # You can pass variables to the template using keyword arguments

    global q
    q = create()
    print(q)
    print(q[0])

    return render_template('base.html', equa=q[0])

@app.route("/validate", methods=["POST"])
def validate():
    x = request.form["xValue"]
    y = request.form["yValue"]
    if [int(x), int(y)] == q[1]:
        flash("Correct! Next Question...", "success")
        return redirect(url_for('index'))
    else:
        flash("Wrong.. x={}, y={}".format(*q[1]), "warning")
        session["nextQues"] = False
        return redirect(url_for('index'))



if __name__ == '__main__':
    app.run(debug=True)
