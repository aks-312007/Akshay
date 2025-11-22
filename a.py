from flask import Flask, request, render_template_string
from markupsafe import escape  # to safely escape user input

app = Flask(__name__)

# Simple HTML template
TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>Safe Echo Example</title>
</head>
<body>
    <h1>Safe Echo</h1>
    <form method="get">
        <label>Enter your name:</label>
        <input type="text" name="name">
        <button type="submit">Submit</button>
    </form>

    {% if name %}
        <p>You entered: {{ name }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    # Get user input from query parameter
    raw_name = request.args.get("name", "")

    # IMPORTANT: escape user input to avoid XSS
    safe_name = escape(raw_name)

    # Render template with the **escaped** name
    return render_template_string(TEMPLATE, name=safe_name)


if __name__ == "__main__":
    app.run(debug=True)
