from flask import Flask, render_template

app = Flask(__name__)

# Sample data — a list of task dictionaries.
# In a real app this would come from a database or CSV file.
tasks = [
    {"title": "Plan IA project", "criterion": "Planning", "date": "2025-09-15"},
    {"title": "Design database schema", "criterion": "Designing", "date": "2025-09-18"},
    {"title": "Build login page", "criterion": "Developing", "date": "2025-09-22"},
    {"title": "Write unit tests", "criterion": "Testing", "date": "2025-09-25"},
    {"title": "Review code with mentor", "criterion": "Planning", "date": "2025-09-28"},
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/tasks")
def list_tasks():
    return render_template("tasks.html", tasks=tasks)


@app.route("/example")
def example():
    return render_template(
        "example.html",
        page_title="Example Page",
        message="This page uses a template!",
    )


if __name__ == "__main__":
    app.run(debug=True)
