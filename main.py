<<<<<<< HEAD
from flask import Flask,render_template,request,redirect,url_for

app = Flask(__name__)

val = []
@app.route('/')
def home():
    task = request.args.get("task","").strip()
    if task:
        val.append(task)
        return redirect(url_for('home')) # it  navigate to url redirect url_for just url show
    return render_template("index.html",task = task,val = val,enumerate=enumerate)


@app.route('/delete')
def delete():
    val.clear()
    return redirect(url_for("home"))


# Delete task
# @app.route("/delete/<int:index>")
# def delete_task(index):
#     if 0 <= index <len(val):
#         val.pop(index)
#     return redirect(url_for("home"))


if __name__ == "__main__":
=======
from flask import Flask,render_template,request,redirect,url_for

app = Flask(__name__)

val = []
@app.route('/')
def home():
    task = request.args.get("task","").strip()
    if task:
        val.append(task)
        return redirect(url_for('home')) # it  navigate to url redirect url_for just url show
    return render_template("index.html",task = task,val = val,enumerate=enumerate)


@app.route('/delete')
def delete():
    val.clear()
    return redirect(url_for("home"))


# Delete task
@app.route("/delete/<int:index>")
def delete_task(index):
    if 0 <= index <len(val):
        val.pop(index)
    return redirect(url_for("home"))


if __name__ == "__main__":
>>>>>>> 67a6724d5d0ca4fdae789a5541a8676165d96b1e
    app.run(debug=True)