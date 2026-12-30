"""Web version of the grade calculator (Flask)."""

from flask import Flask, render_template_string, request

from grade_calculator import WEIGHTS, calculate_final_mark, get_grade, save_result

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Student Grade Calculator</title>
  <style>
    body { font-family: Verdana, sans-serif; background: #eef3f1; color: #17332b;
           max-width: 24rem; margin: 2rem auto; padding: 0 1rem; }
    label { display: block; margin-top: .8rem; }
    input, button { width: 100%; box-sizing: border-box; padding: .6rem; font-size: 1rem; }
    button { margin-top: 1.2rem; background: #17664f; color: white; border: 0; cursor: pointer; }
    .result { border-top: 3px solid #17664f; margin-top: 1.5rem; }
    .grade { font-size: 3rem; margin: .5rem 0; }
  </style>
</head>
<body>
  <h1>Student Grade Calculator</h1>
  <form method="post">
    <label>Student name
      <input name="name" value="{{ request.form.get('name', '') }}" required>
    </label>
    <label>Programme
      <input name="programme" value="{{ request.form.get('programme', '') }}" required>
    </label>
    <label>Course
      <input name="course" value="{{ request.form.get('course', '') }}" required>
    </label>
    {% for component, weight in weights.items() %}
    <label>{{ component }} ({{ weight }}%)
      <input name="{{ component }}" type="number" min="0" max="100" step="0.01"
             value="{{ request.form.get(component, '') }}" required>
    </label>
    {% endfor %}
    <button>Calculate grade</button>
  </form>

  {% if error %}<p role="alert">{{ error }}</p>{% endif %}
  {% if result %}
  <div class="result">
    <p class="grade">{{ result.letter }}</p>
    <p>{{ request.form['name'] }}: final mark {{ "%.2f"|format(result.mark) }},
       grade point {{ "%.2f"|format(result.point) }} out of 4.00</p>
  </div>
  {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    """Show the form and, after submission, the result."""
    result = error = None
    if request.method == "POST":
        try:
            marks = {name: float(request.form[name]) for name in WEIGHTS}
            if not all(0 <= mark <= 100 for mark in marks.values()):
                raise ValueError
        except (KeyError, ValueError):
            error = "Enter every mark as a number from 0 to 100."
        else:
            final_mark = calculate_final_mark(marks)
            letter, point = get_grade(final_mark)
            save_result(request.form.get("name", ""), request.form.get("programme", ""),
                        request.form.get("course", ""), final_mark, letter, point)
            result = {"mark": final_mark, "letter": letter, "point": point}
    return render_template_string(PAGE, weights=WEIGHTS, result=result, error=error)


if __name__ == "__main__":
    app.run(debug=False)
