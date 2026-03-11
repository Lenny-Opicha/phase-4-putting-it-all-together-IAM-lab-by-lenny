from flask import Flask, request, jsonify, session
from flask_migrate import Migrate
from models import db, User, Recipe

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "secret"

db.init_app(app)
migrate = Migrate(app, db)


# -----------------------------
# SIGNUP
# -----------------------------
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    try:
        new_user = User(
            username=data["username"],
            image_url=data.get("image_url"),
            bio=data.get("bio")
        )
        # Set password using your model's setter
        new_user.password_hash = data["password"]

        db.session.add(new_user)
        db.session.commit()

        session["user_id"] = new_user.id

        return jsonify({
            "id": new_user.id,
            "username": new_user.username,
            "image_url": new_user.image_url,
            "bio": new_user.bio
        }), 201

    except Exception as e:
        return {"error": "Signup failed", "message": str(e)}, 422


# -----------------------------
# LOGIN
# -----------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data.get("username")).first()

    if user and user.authenticate(data.get("password")):
        session["user_id"] = user.id
        return jsonify({
            "id": user.id,
            "username": user.username,
            "image_url": user.image_url,
            "bio": user.bio
        }), 200

    return {"error": "Unauthorized"}, 401


# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout", methods=["DELETE"])
def logout():
    user_id = session.get("user_id")

    if user_id:
        session.pop("user_id")
        return {}, 204

    return {"error": "Unauthorized"}, 401


# -----------------------------
# CHECK SESSION
# -----------------------------
@app.route("/check_session", methods=["GET"])
def check_session():
    user_id = session.get("user_id")

    if user_id:
        user = User.query.get(user_id)
        return jsonify({
            "id": user.id,
            "username": user.username,
            "image_url": user.image_url,
            "bio": user.bio
        }), 200

    return {"error": "Unauthorized"}, 401


# -----------------------------
# RECIPES
# -----------------------------
@app.route("/recipes", methods=["GET"])
def get_recipes():
    user_id = session.get("user_id")

    if not user_id:
        return {"error": "Unauthorized"}, 401

    recipes = Recipe.query.filter_by(user_id=user_id).all()

    recipes_list = [
        {
            "id": recipe.id,
            "title": recipe.title,
            "instructions": recipe.instructions,
            "minutes_to_complete": recipe.minutes_to_complete
        } for recipe in recipes
    ]

    return jsonify(recipes_list), 200


@app.route("/recipes", methods=["POST"])
def create_recipe():
    user_id = session.get("user_id")

    if not user_id:
        return {"error": "Unauthorized"}, 401

    data = request.get_json()

    try:
        recipe = Recipe(
            title=data["title"],
            instructions=data["instructions"],
            minutes_to_complete=data["minutes_to_complete"],
            user_id=user_id
        )

        db.session.add(recipe)
        db.session.commit()

        return jsonify({
            "id": recipe.id,
            "title": recipe.title,
            "instructions": recipe.instructions,
            "minutes_to_complete": recipe.minutes_to_complete
        }), 201

    except Exception as e:
        return {"error": "Validation error", "message": str(e)}, 422


if __name__ == "__main__":
    app.run(port=5555, debug=True) 