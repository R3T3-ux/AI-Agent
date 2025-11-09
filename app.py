from flask import Flask, request
import random

app = Flask(__name__)

# Recipe database with image links
recipes_db = [
    {
        "name": "Chicken Stir-Fry",
        "ingredients": ["chicken", "tomato", "bell pepper", "onion", "broccoli"],
        "instructions": "Stir-fry chicken with vegetables. Serve hot.",
        "image": "https://image2url.com/images/1762645909396-beb8daf6-6402-455b-b644-0b3dda9af127.webp"
    },
    {
        "name": "Mediterranean Chicken Bowl",
        "ingredients": ["chicken", "tomato", "bell pepper", "onion", "garlic", "herbs"],
        "instructions": "Roast chicken and veggies, add garlic sauce and herbs.",
        "image": "https://image2url.com/images/1762646392316-2bfb0307-d077-4ee0-adc3-82398c841aad.webp"
    },
    {
        "name": "Vegetable Omelette",
        "ingredients": ["egg", "tomato", "bell pepper", "onion"],
        "instructions": "Whisk eggs, add veggies, cook on pan until golden.",
        "image": "https://image2url.com/images/1762648249792-23826efe-ab84-4ac0-9d67-ea8821ef41ee.webp"
    },
    {
        "name": "Tomato Pasta",
        "ingredients": ["pasta", "tomato", "garlic", "basil"],
        "instructions": "Cook pasta and toss with tomato sauce and garlic.",
        "image": "https://image2url.com/images/1762647711521-fe52789e-e8ff-401e-955e-be0d2e2ab59c.webp"
    },
    {
        "name": "Fried Rice",
        "ingredients": ["rice", "egg", "carrot", "peas", "onion"],
        "instructions": "Stir-fry rice with vegetables and scrambled eggs.",
        "image": "https://image2url.com/images/1762647788044-45b3c459-d04d-4d37-b02a-a1b7269f0ecc.webp"
    },
    {
        "name": "Grilled Cheese Sandwich",
        "ingredients": ["bread", "cheese", "butter"],
        "instructions": "Grill bread with cheese until golden brown.",
        "image": "https://image2url.com/images/1762647895515-e599eb1a-fc32-4837-b6fa-fdbbd65ba950.webp"
    },
    {
        "name": "Veggie Salad",
        "ingredients": ["lettuce", "tomato", "cucumber", "carrot"],
        "instructions": "Mix all vegetables and serve with dressing.",
        "image": "https://image2url.com/images/1762650232646-b7ee8e72-9e18-4601-b5ab-e291743b41c3.webp"
    },
    {
        "name": "Chicken Soup",
        "ingredients": ["chicken", "carrot", "celery", "onion"],
        "instructions": "Boil chicken and vegetables to make a hearty soup.",
        "image": "https://image2url.com/images/1762648057466-b8e44e52-b1d3-4458-870b-8256537fe277.webp"
    }
]

# Ingredient twist dictionary
ingredient_twists = {
    "chicken": ["Marinate with herbs for approx 30 minutes", "Add a drizzle of lemon juice"],
    "tomato": ["Roast for a smoky flavor", "Blend into a fresh sauce"],
    "bell pepper": ["Grill for extra sweetness", "Dice and add crunch"],
    "onion": ["Caramelize to elevate sweetness", "Mix raw for a fresh bite"],
    "egg": ["Whisk with milk for fluffiness", "Add a pinch of spice"],
    "cheese": ["Melt on top for gooey goodness", "Combine with herbs for aroma"],
    "rice": ["Toast before cooking for nutty flavor", "Mix with vegetables for color"],
    "pasta": ["Toss with garlic and olive oil", "Add a sprinkle of chili flakes"],
    "lettuce": ["Toss with citrus dressing", "Mix with nuts for crunch"],
    "carrot": ["Roast for sweetness", "Grate raw into salad"],
    "celery": ["Sauté with spices", "Add for crunch in soups"],
    "cucumber": ["Slice thinly for freshness", "Mix into yogurt dressing"],
    "garlic": ["Roast for depth of flavor", "Mince and sauté lightly"],
    "herbs": ["Chop fresh for aroma", "Mix with olive oil"],
    "butter": ["Brown it for nutty flavor", "Mix with garlic for richness"],
    "peas": ["Steam for sweetness", "Add at the last minute to retain color"],
    "bread": ["Toast lightly for crispiness", "Brush with garlic butter"],
}

def find_recipes(user_ingredients):
    user_set = set([i.lower().strip() for i in user_ingredients])
    matches = []
    for recipe in recipes_db:
        common = set(recipe["ingredients"]) & user_set
        if common:
            matches.append((len(common), recipe))
    matches.sort(reverse=True, key=lambda x: x[0])
    return [r[1] for r in matches]

def generate_elevation(recipe, user_ingredients):
    elevations = []
    for ing in recipe["ingredients"]:
        if ing in user_ingredients and ing in ingredient_twists:
            elevations.append(random.choice(ingredient_twists[ing]))
    return elevations if elevations else ["No extra twist, cook as usual!"]

@app.route("/", methods=["GET", "POST"])
def home():
    response = """
    <body style="font-family:'Poppins', Arial, sans-serif; text-align:center; padding:30px; 
    background: linear-gradient(270deg, #ffecd2, #fcb69f, #ffdac1, #ffe5b9);
    background-size: 800% 800%;
    animation: gradientShift 15s ease infinite;">

    <style>
        @keyframes gradientShift {
            0% {background-position: 0% 50%;}
            50% {background-position: 100% 50%;}
            100% {background-position: 0% 50%;}
        }
        .glow {
            text-shadow: 0 0 10px #fff, 0 0 20px #ffb347, 0 0 30px #ff6600;
        }
        .button:hover {
            transform: scale(1.1);
            box-shadow: 0 0 20px #ffa94d;
            transition: 0.3s ease;
        }
        .card {
            transition: 0.4s ease;
            opacity: 0;
            animation: fadeIn 1s ease forwards;
        }
        .card:nth-child(2) {animation-delay: 0.2s;}
        .card:nth-child(3) {animation-delay: 0.4s;}
        .card:nth-child(4) {animation-delay: 0.6s;}
        @keyframes fadeIn {
            from {opacity: 0; transform: translateY(15px);}
            to {opacity: 1; transform: translateY(0);}
        }
        .food-img {
            width: 300px;
            border-radius: 15px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
            margin-top: 15px;
            animation: float 4s ease-in-out infinite;
        }
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-6px); }
        }
    </style>

    <h1 class="glow" style="color:#ff6600; font-size:50px;">🍲 <b>Leftover Food Optimizer 2000</b> 🍲</h1>
    <img src='https://cdn-icons-png.flaticon.com/512/1046/1046784.png' width='100' style='margin-top:10px;'>
    <p style="color:#333; font-weight:bold; font-size:18px;">Enter your leftover ingredients and discover <span style='color:#ff3300;'>elevated</span> recipes!</p>
    """

    if request.method == "POST":
        ingredients_text = request.form.get("ingredients", "")
        user_ingredients = [i.strip().lower() for i in ingredients_text.split(",") if i.strip()]
        recipes = find_recipes(user_ingredients)

        response += "<hr><h2 style='color:#ff3300; font-size:32px;'>🍽️ Tasty Recipe Suggestions 🍽️</h2>"

        if recipes:
            for idx, recipe in enumerate(recipes, 1):
                elevations = generate_elevation(recipe, user_ingredients)
                response += f"""
                <div class='card' style='background:linear-gradient(135deg, #fff8e1, #ffe0b2); padding:20px; margin:20px auto; border-radius:15px; width:70%; box-shadow:0 4px 10px rgba(0,0,0,0.1);'>
                <h3 style='color:#cc5200; font-size:26px;'>Recipe {idx}: <b>{recipe['name']}</b></h3>
                <img src='{recipe['image']}' class='food-img'>
                <p style='font-size:18px;'><b>Ingredients:</b> {', '.join(recipe['ingredients'])}</p>
                <p style='font-size:18px;'><b>Instructions:</b> {recipe['instructions']}</p>
                <p style='color:#006600; font-weight:bold; font-size:20px;'>Pro Tip✨:</p>
                <ul style='color:#006600; text-align:left; font-size:17px; font-weight:bold;'>"""
                for tip in elevations:
                    response += f"<li>{tip}</li>"
                response += "</ul></div>"
        else:
            response += "<p style='color:red; font-weight:bold; font-size:20px;'>⚠️ No recipes found! Try different ingredients. ⚠️</p>"

        response += '<a href="/" class="button" style="display:inline-block; margin-top:20px; color:#fff; background:linear-gradient(135deg, #ff6600, #ff9900); padding:10px 20px; border-radius:10px; text-decoration:none; font-weight:bold; box-shadow:2px 2px 6px rgba(0,0,0,0.2); transition:0.3s;">RETRY!</a>'
    else:
        response += """
        <form method="POST" style="margin-top:30px;">
            <input type="text" name="ingredients" placeholder="e.g. chicken, tomato, onion" size="50" 
                style="padding:12px; border-radius:8px; border:1px solid #ccc; font-size:16px; width:50%;">
            <button type="submit" class="button"
                style="padding:12px 20px; border:none; border-radius:8px; background:linear-gradient(135deg, #ff6600, #ff9900); color:white; font-weight:bold; cursor:pointer; box-shadow:2px 2px 6px rgba(0,0,0,0.2); transition:0.3s;">
                🍽️ Find Recipes
            </button>
        </form>
        <br><img src='https://cdn-icons-png.flaticon.com/512/706/706164.png' width='120' style='opacity:0.8;'>
        """

    response += "<footer style='margin-top:40px; color:#555; font-weight:bold;'>© 2025 Leftover Food Optimizer 2000 | Elevate the Ordinary 🌿</footer></body>"
    return response

if __name__ == "__main__":
    app.run(debug=True)
