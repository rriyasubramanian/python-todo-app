from flask import Flask, request, redirect, url_for

app = Flask(__name__)

tasks = []
@app.route('/')
def index():
    return '''
<h1>Todo App</h1>
<form method="POST" action="/add">
    <input type="text" name="task" placeholder="Enter task">
    <button type="submit">Add</button>
</form>
<ul>
''' + "".join(f"<li>{t} <a href='/delete/{i}'>❌</a></li>" for i, t in enumerate(tasks)) + '''
</ul>
'''
@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    tasks.append(task)
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for('index'))

app.run(host='0.0.0.0', port=5000)