# Simple Python website using Flask
# Save this file as app.py

from flask import Flask, render_template_string, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'surprise_secret_key'

# HTML template (kept inside Python for simplicity)
CONFIRM_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Confirm Identity</title>
<style>
body{background:#020617;color:#e5e7eb;font-family:sans-serif;display:flex;justify-content:center;align-items:center;height:100vh}
.box{background:#020617;padding:40px;border-radius:18px;width:420px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,0.7)}
button{margin-top:20px;padding:12px 20px;border:none;border-radius:12px;background:#6366f1;color:white;font-weight:bold;cursor:pointer}
</style>
</head>
<body>
<div class="box">
<h2>Before we continue…</h2>
<p>To confirm it's really you, I need you to take a small test.</p>
<form method="POST">
<button type="submit">Next →</button>
</form>
</div>
</body>
</html>
"""

QUIZ_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Question {{ index }}</title>
<style>
body{background:#0f172a;color:#e5e7eb;font-family:sans-serif;display:flex;justify-content:center;align-items:center;height:100vh}
.card{background:#020617;padding:35px;border-radius:18px;width:480px}
.option{margin:10px 0}
button{margin-top:20px;width:100%;padding:12px;border:none;border-radius:12px;background:#38bdf8;font-weight:bold}
</style>
</head>
<body>
<div class="card">
<h3>Question {{ index }} of {{ total }}</h3>
<p>{{ question.q }}</p>
<form method="POST">
{% for opt in question.options %}
<div class="option">
<input type="radio" name="option" value="{{ loop.index0 }}" required> {{ opt }}
</div>
{% endfor %}
<button type="submit">Next</button>
</form>
</div>
</body>
</html>
"""

VIDEO_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Surprise 🎉</title>
<style>
body{background:black;color:white;display:flex;justify-content:center;align-items:center;height:100vh}
video{width:80%;border-radius:16px}
</style>
</head>
<body>
<video controls autoplay>
<source src="/static/surprise.mp4" type="video/mp4">
Your browser does not support video.
</video>
</body>
</html>
"""

FAILED_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Oops</title>
<style>
body{background:#020617;color:#e5e7eb;font-family:sans-serif;display:flex;justify-content:center;align-items:center;height:100vh}
</style>
</head>
<body>
<h2>Nice try 😄 but this surprise is not for you.</h2>
</body>
</html>
"""

LOADING_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Verifying...</title>
<style>
body{background:#020617;color:#e5e7eb;font-family:sans-serif;display:flex;justify-content:center;align-items:center;height:100vh}
.box{text-align:center}
.loader{margin:30px auto;border:6px solid #1e293b;border-top:6px solid #6366f1;border-radius:50%;width:60px;height:60px;animation:spin 1s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
</style>
<script>
setTimeout(() => { window.location.href = '/success'; }, 3500);
</script>
</head>
<body>
<div class="box">
<h2>Verifying identity…</h2>
<p>Please wait</p>
<div class="loader"></div>
</div>
</body>
</html>
"""

VIDEO_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Surprise 🎉</title>
<style>
body{background:black;color:white;display:flex;justify-content:center;align-items:center;height:100vh;flex-direction:column}
video{width:80%;border-radius:16px}
</style>
</head>
<body>

<video controls autoplay>
<source src="/static/surprise.mp4" type="video/mp4">
</video>
</body>
</html>
"""

# -------- QUIZ DATA (EDIT THESE) --------
QUESTIONS = [
    {
        "q": "From where did the term 'garam gas' originate?",
        "options": ["Instagram reels", "WhatsApp", "YouTube", "School"],
        "answer": 0
    },
    {
        "q": "What is your favourite colour?",
        "options": ["Red", "Blue", "Black", "None"],
        "answer": 3
    },
    {
        "q": "Whose house would you never step into?",
        "options": ["Manas", "Tarunya", "Sohani", "Sana"],
        "answer": 3
    },
    {
        "q": "Who is the utta monster?",
        "options": ["Sthiti", "Crystal", "Sana", "Vadi"],
        "answer": 0
    }
]

# -------- PAGE 1: CONFIRMATION --------
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        session['score'] = 0
        session['q_index'] = 0
        return redirect(url_for('quiz'))
    return render_template_string(CONFIRM_PAGE)

# -------- PAGE 2: QUIZ --------
@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    q_index = session.get('q_index', 0)
    score = session.get('score', 0)

    if q_index >= len(QUESTIONS):
        if score == len(QUESTIONS):
            return redirect(url_for('success'))
        else:
            return redirect(url_for('failed'))

    question = QUESTIONS[q_index]

    if request.method == 'POST':
        selected = int(request.form.get('option'))
        if selected == question['answer']:
            session['score'] = score + 1
        session['q_index'] = q_index + 1
        return redirect(url_for('quiz'))

    return render_template_string(QUIZ_PAGE, question=question, index=q_index + 1, total=len(QUESTIONS))

# -------- PAGE 3: SUCCESS --------
@app.route('/success')
def success():
    return render_template_string(VIDEO_PAGE)

# -------- PAGE 4: FAILED --------
@app.route('/failed')
def failed():
    return render_template_string(FAILED_PAGE)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)

