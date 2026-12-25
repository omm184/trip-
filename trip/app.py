import os
from functools import wraps
from flask import session, redirect, url_for, flash
from flask import Flask, render_template, request
from destination import get_all_destinations, search_destinations

from auth import bp as auth_bp


app = Flask(__name__, template_folder ="templates")

app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-change-me")

app.register_blueprint(auth_bp)



def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to view destinations.", "warning")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapped_view







@app.route("/")
@login_required
def home():
    destinations = get_all_destinations()
    return render_template("index.html", destinations=destinations)



@app.route("/search")
def search():
    keyword = request.args.get("q", "")

    if keyword:
        destinations = search_destinations(keyword)
    else:
        destinations = get_all_destinations()

    return render_template("index.html", destinations=destinations, q=keyword)


if __name__ == "__main__":
    app.run(debug=True)