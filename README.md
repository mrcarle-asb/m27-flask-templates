# Assignment 2: Templates

## Overview

Open `app.py` and look at the routes for `/`, `/about`, and `/tasks`. All three build their HTML as Python strings right inside the route function. It works, but it is ugly, hard to read, and impossible to maintain.

Now look at the `/example` route. Instead of returning a string, it calls `render_template("example.html")`. The HTML lives in a separate file inside the `templates/` folder. Open `templates/example.html` and notice that it **extends** `base.html` -- it gets the nav bar, footer, and styling for free.

Your job is to move the three ugly routes over to templates so every page uses `base.html`.

## Setup

1. Open this repository in GitHub Codespaces (or your local environment).
2. Start the server:
   ```
   flask run --debug
   ```
3. Visit each route in your browser: `/`, `/about`, `/tasks`, `/example`. Compare how they look.

## Requirements

Complete each step and test in your browser before moving on.

1. **Study the example.** Read the `/example` route in `app.py` and its template `templates/example.html`. Understand how `render_template()` passes variables and how `{% extends "base.html" %}` provides the shared layout.

2. **Create `templates/index.html`.** It should extend `base.html`. Move the welcome content from the `/` route into a `{% block content %}` block. Update the `/` route in `app.py` to use `render_template("index.html")` instead of returning a string.

3. **Create `templates/about.html`.** Same idea. Extend `base.html`, move the about content into the block, update the route.

4. **Create `templates/tasks.html`.** This is the important one.
   - The route should pass `sample_tasks` to the template: `render_template("tasks.html", tasks=sample_tasks)`
   - In the template, use a `{% for %}` loop to display each task in a table (or list -- your choice).
   - Display the task's title, criterion, and date.

5. **Add a conditional.** In your tasks template, use at least one `{% if %}` statement. For example:
   - Display "Planning" tasks in **bold**.
   - Show a different background color for each criterion.
   - Add an icon or label next to certain task types.

6. **(Stretch) Add your own route.** Create a new route and a new template that extends `base.html`. Add a link to it in `base.html`'s nav bar so it appears on every page.

## How to Test

- Every page should show the same nav bar at the top and the same footer at the bottom. That means `base.html` is working.
- The `/tasks` page should show all 5 sample tasks with their title, criterion, and date.
- At least one `{% if %}` conditional should visibly change the page (bold text, color, etc.).
- After you finish, the three inline-HTML routes in `app.py` should each be a single `return render_template(...)` call. No more giant HTML strings.
