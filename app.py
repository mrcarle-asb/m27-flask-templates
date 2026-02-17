from flask import Flask, render_template

app = Flask(__name__)

# Sample data — a list of task dictionaries.
# In a real app this would come from a database. For now it lives here.
sample_tasks = [
    {"title": "Plan IA project", "criterion": "Planning", "date": "2025-09-15"},
    {"title": "Design database schema", "criterion": "Designing", "date": "2025-09-18"},
    {"title": "Build login page", "criterion": "Developing", "date": "2025-09-22"},
    {"title": "Write unit tests", "criterion": "Testing", "date": "2025-09-25"},
    {"title": "Review code with mentor", "criterion": "Planning", "date": "2025-09-28"},
]


# ---------------------------------------------------------------------------
# Routes that return INLINE HTML (ugly on purpose — you will fix these)
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return """<!DOCTYPE html>
<html>
<head><title>Home</title></head>
<body>
<h1>Welcome to the Record of Tasks</h1>
<p>This is a simple Flask app for tracking IB CS project tasks.</p>
<p><a href="/">Home</a> | <a href="/about">About</a> | <a href="/tasks">Tasks</a> | <a href="/example">Example</a></p>
</body>
</html>"""


@app.route("/about")
def about():
    return """<!DOCTYPE html>
<html>
<head><title>About</title></head>
<body>
<p><a href="/">Home</a> | <a href="/about">About</a> | <a href="/tasks">Tasks</a> | <a href="/example">Example</a></p>
<h1>About This App</h1>
<p>This app helps IB Computer Science students track their project tasks
across the four criteria: Planning, Designing, Developing, and Testing.</p>
<p>Built with Flask for the M27 IBCS course.</p>
</body>
</html>"""


@app.route("/tasks")
def tasks():
    # Build the entire HTML page as one giant string. Yes, this is awful.
    # That's the point. You will replace this with a template.
    html = "<!DOCTYPE html><html><head><title>Tasks</title></head><body>"
    html += "<p><a href='/'>Home</a> | <a href='/about'>About</a> | <a href='/tasks'>Tasks</a> | <a href='/example'>Example</a></p>"
    html += "<h1>All Tasks</h1>"
    html += "<table border='1' cellpadding='5'>"
    html += "<tr><th>Title</th><th>Criterion</th><th>Date</th></tr>"
    for task in sample_tasks:
        html += "<tr>"
        html += "<td>" + task["title"] + "</td>"
        html += "<td>" + task["criterion"] + "</td>"
        html += "<td>" + task["date"] + "</td>"
        html += "</tr>"
    html += "</table>"
    html += "<p>Total tasks: " + str(len(sample_tasks)) + "</p>"
    html += "</body></html>"
    return html


# ---------------------------------------------------------------------------
# This route ALREADY uses a template — study this pattern, then apply it
# to the three routes above.
# ---------------------------------------------------------------------------

@app.route("/example")
def example():
    return render_template(
        "example.html",
        page_title="Example Page",
        message="This page uses a template!",
    )


if __name__ == "__main__":
    app.run(debug=True)
