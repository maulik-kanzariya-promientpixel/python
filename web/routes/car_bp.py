from flask import Blueprint,render_template,request,jsonify
car_bp = Blueprint("cars",__name__,template_folder="../templates")

@car_bp.route("/")
def index():
    return render_template("index.html")




