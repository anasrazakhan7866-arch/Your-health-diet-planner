from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_exercise_details(exercises, age):
    personalized = []
    for ex in exercises:
        name = ex["name"]
        icon = ex["icon"]

        # Adjust duration and rest based on age
        if age < 25:
            rest = "30 sec"
        elif age < 40:
            rest = "45 sec"
        else:
            rest = "1 min"

        # Unique instructions
        instructions = {
            "Brisk walking": "Walk at a steady pace. Keep your back straight.",
            "Jumping jacks": "Jump with arms and legs wide. Keep knees soft.",
            "Plank": "Keep your body straight. Tighten core muscles.",
            "Push-ups": "Keep back straight. Go down slowly.",
            "Squats": "Keep feet shoulder width apart. Back straight."
        }

        personalized.append({
            "name": name,
            "icon": icon,
            "duration": ex["time"],
            "rest": rest,
            "instruction": instructions.get(name, "Perform carefully.")
        })
    return personalized


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        age = int(request.form["age"])
        weight = float(request.form["weight"])
        goal = request.form["goal"]
        budget = int(request.form["budget"])

        # ---------- WEIGHT CATEGORY ----------
        if weight < 55:
            weight_cat = "low"
        elif weight <= 75:
            weight_cat = "medium"
        else:
            weight_cat = "high"

        # ---------- BUDGET CATEGORY ----------
        if budget < 500:
            budget_cat = "low"
        elif budget <= 1000:
            budget_cat = "medium"
        else:
            budget_cat = "high"

        # ---------- DIET LOGIC ----------
        plans = []
        if goal == "weight loss":
            if weight_cat == "low":
                plans = [
                    {"name": "Fruit bowl", "calories": 150},
                    {"name": "Vegetable soup", "calories": 120},
                    {"name": "Boiled eggs (2)", "calories": 140}
                ]
            elif weight_cat == "medium":
                if budget_cat == "low":
                    plans = [
                        {"name": "Vegetable salad", "calories": 180},
                        {"name": "Sprouts", "calories": 160}
                    ]
                elif budget_cat == "medium":
                    plans = [
                        {"name": "Oatmeal with fruits", "calories": 250},
                        {"name": "Grilled chicken salad", "calories": 300}
                    ]
                else:
                    plans = [
                        {"name": "Quinoa salad", "calories": 280},
                        {"name": "Grilled fish", "calories": 320}
                    ]
            else:
                plans = [
                    {"name": "Green salad", "calories": 150},
                    {"name": "Steamed vegetables", "calories": 180},
                    {"name": "Low-fat curd", "calories": 120}
                ]
        else:  # weight gain
            if weight_cat == "low":
                if budget_cat == "low":
                    plans = [
                        {"name": "Banana shake", "calories": 300},
                        {"name": "Peanut butter sandwich", "calories": 350}
                    ]
                elif budget_cat == "medium":
                    plans = [
                        {"name": "Milk banana smoothie", "calories": 450},
                        {"name": "Boiled eggs (4)", "calories": 300}
                    ]
                else:
                    plans = [
                        {"name": "Protein shake", "calories": 550},
                        {"name": "Paneer meal", "calories": 500}
                    ]
            elif weight_cat == "medium":
                plans = [
                    {"name": "Chicken & rice", "calories": 500},
                    {"name": "Curd with dry fruits", "calories": 450}
                ]
            else:
                plans = [
                    {"name": "Balanced protein meal", "calories": 450},
                    {"name": "Complex carbs & veggies", "calories": 400}
                ]

        # ---------- EXERCISES BASE ----------
        if goal == "weight loss":
            exercises_base = [
                {"name": "Brisk walking", "time": "30 min", "icon": "🚶"},
                {"name": "Jumping jacks", "time": "3 × 30 sec", "icon": "🔥"},
                {"name": "Plank", "time": "3 × 30 sec", "icon": "🧘"}
            ]
        else:
            exercises_base = [
                {"name": "Push-ups", "time": "3 × 10 reps", "icon": "💪"},
                {"name": "Squats", "time": "3 × 15 reps", "icon": "🏋️"},
                {"name": "Plank", "time": "3 × 30 sec", "icon": "🔥"}
            ]

        exercises = calculate_exercise_details(exercises_base, age)

        return render_template(
            "result.html",
            name=name,
            age=age,
            weight=weight,
            goal=goal,
            budget=budget,
            plans=plans,
            exercises=exercises
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run()
