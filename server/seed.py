# seed.py
from models import db, User, Recipe
from app import app

with app.app_context():
    print("Deleting all records...")
    Recipe.query.delete()
    User.query.delete()
    db.session.commit()

    print("Creating users...")
    users_data = [
        {
            "username": "breeves",
            "password": "password123",
            "bio": "High far including again behind successful.",
            "image_url": "https://placekitten.com/578/905"
        },
        {
            "username": "heidimartinez",
            "password": "password123",
            "bio": "Head maintain admit every. Poor house treat quality task ball. Yard knowledge audience skin career turn.",
            "image_url": "https://picsum.photos/67/526"
        },
        {
            "username": "johndoe",
            "password": "password123",
            "bio": "Always looking to learn new recipes and experiment in the kitchen.",
            "image_url": "https://placekitten.com/500/500"
        }
    ]

    users = []
    for u in users_data:
        user = User(
            username=u["username"],
            bio=u["bio"],
            image_url=u["image_url"]
        )
        user.password = u["password"]  # This will generate _password_hash
        db.session.add(user)
        users.append(user)

    db.session.commit()  # now all users have IDs

    print("Creating recipes...")
    recipes_data = [
        {
            "title": "Pancakes",
            "instructions": "Mix flour, eggs, milk, and sugar thoroughly. Cook each pancake carefully on a skillet until golden brown on both sides.",
            "minutes_to_complete": 15,
            "user": users[0]
        },
        {
            "title": "Fresh Garden Salad",
            "instructions": "Chop lettuce, tomatoes, cucumbers, and onions finely. Toss them together with olive oil, lemon juice, salt, and pepper before serving.",
            "minutes_to_complete": 10,
            "user": users[1]
        },
        {
            "title": "Spaghetti Marinara",
            "instructions": "Boil spaghetti pasta until al dente. Prepare tomato sauce with garlic, onions, and herbs. Mix pasta with sauce and cook together for a few minutes.",
            "minutes_to_complete": 20,
            "user": users[2]
        }
    ]

    for r in recipes_data:
        recipe = Recipe(
            title=r["title"],
            instructions=r["instructions"],
            minutes_to_complete=r["minutes_to_complete"],
            user=r["user"]
        )
        db.session.add(recipe)

    db.session.commit()
    print("Seeding complete!") 