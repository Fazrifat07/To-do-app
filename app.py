from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>To-Do App</title>
    <style>
        body {
            font-family: Arial;
            background-color: #f2f2f2;
            padding: 40px;
        }
        .box {
            width: 450px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 10px;
        }
        input {
            padding: 10px;
            width: 70%;
        }
        button {
            padding: 10px;
            cursor: pointer;
        }
        li {
            margin-top: 10px;
            background: #eee;
            padding: 10px;
            list-style: none;
            display: flex;
            justify-content: space-between;
        }
    </style>
</head>
<body>
    <div class="box">
        <h1>Simple To-Do Application</h1>

        <form action="/add" method="POST">
            <input type="text" name="task" placeholder="Enter task" required>
            <button type="submit">Add</button>
        </form>

        <h3>Task List</h3>

        <ul>
        {% for task in tasks %}
            <li>
                {{ task }}
                <form action="/delete/{{ loop.index0 }}" method="POST">
                    <button type="submit">Delete</button>
                </form>
            </li>
        {% else %}
            <p>No task added yet.</p>
        {% endfor %}
        </ul>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task:
        tasks.append(task)
    return redirect("/")

@app.route("/delete/<int:index>", methods=["POST"])
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
