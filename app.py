from flask import Flask, request, send_file
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

app = Flask(__name__)
users = {"student@gmail.com": "test123"}

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        data = {
            "name": request.form["name"],
            "email": request.form["email"],
            "phone": request.form["phone"],
            "education": request.form["education"],
            "skills": request.form["skills"],
            "objective": request.form["objective"]
        }

        return f"""
        <html>
        <body style="font-family:Arial;text-align:center;background:#eaf2ff;padding:40px;">
        <h1>Resume Created Successfully!</h1>
        <h2>{data['name']}</h2>
        <p>Email: {data['email']}</p>
        <p>Phone: {data['phone']}</p>
        <p>Education: {data['education']}</p>
        <p>Skills: {data['skills']}</p>
        <p>Objective: {data['objective']}</p>

        <form action="/download" method="POST">
        {''.join(f'<input type="hidden" name="{k}" value="{v}">' for k, v in data.items())}
        <button style="padding:12px;background:green;color:white;">
        Download Resume PDF
        </button>
        </form>
        <br><a href="/">Go Back</a>
        </body></html>
        """

    return """
    <html>
    <body style="font-family:Arial;text-align:center;background:linear-gradient(135deg,#dbeafe,#ffffff);padding:40px;">
    <h1 style="color:#173b75;">CareerPilot AI</h1>
    <h2>Professional Resume Builder</h2>
    <h3>Build Your Future With CareerPilot AI</h3>
        <p>Create your resume, test your skills and discover your career path.</p>

    <a href="/login">Student Login</a> |
    <a href="/signup">Sign Up</a> |
    <a href="/career">Career Guidance</a> |
    <a href="/skills">Skills Test</a>

    <form method="POST">
    <p>Student Name</p>
    <input name="name" required>

    <p>Email Address</p>
    <input name="email" type="email" required>

    <p>Phone Number</p>
    <input name="phone" required>

    <p>Education</p>
    <input name="education" required>

    <p>Technical Skills</p>
    <input name="skills" required>

    <p>Career Objective</p>
    <textarea name="objective" required></textarea>

    <br><br>
    <button type="submit" style="padding:12px;background:#173b75;color:white;">
    Create My Resume
    </button>
    </form>
    </body>
    </html>
    """

@app.route("/download", methods=["POST"])
def download():
    data = request.form
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, 800, "MY RESUME")

    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(50, 760, data["name"])

    pdf.setFont("Helvetica", 11)
    y = 720

    fields = [
        ("Email", data["email"]),
        ("Phone", data["phone"]),
        ("Education", data["education"]),
        ("Skills", data["skills"]),
        ("Career Objective", data["objective"])
    ]

    for title, value in fields:
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, title + ":")
        y -= 20

        pdf.setFont("Helvetica", 11)
        for line in value.splitlines():
            pdf.drawString(60, y, line[:90])
            y -= 18
        y -= 12

    pdf.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="My_Resume.pdf",
        mimetype="application/pdf"
    )
@app.route("/skills", methods=["GET", "POST"])
def skills():
    if request.method == "POST":
        score = 0
        if request.form.get("q1") == "HTML":
            score += 1
        if request.form.get("q2") == "Both":
            score += 1
        return f"<h1>Your Score: {score}/2</h1><a href='/skills'>Try Again</a>"

    return """
    <html>
    <body style="font-family:Arial;text-align:center;background:#eaf2ff;padding:30px;">
    <h1>Student Skills Test</h1>
    <form method="POST">
    <h3>1. Which language is used for web development?</h3>
    <input type="radio" name="q1" value="HTML" required> HTML<br>
    <input type="radio" name="q1" value="Python"> Python<br>
    <input type="radio" name="q1" value="Java"> Java<br>

    <h3>2. Which language is used for programming?</h3>
    <input type="radio" name="q2" value="Python" required> Python<br>
    <input type="radio" name="q2" value="JavaScript"> JavaScript<br>
    <input type="radio" name="q2" value="Both"> Both<br><br>

    <button type="submit">Submit Test</button>
    </form>
    </body>
    </html>
    """
@app.route("/career")
def career():
    return """
    <html>
    <body style="font-family:Arial;text-align:center;background:#eaf2ff;padding:40px;">
    <h1>AI Career Guidance</h1>
    <h2>Welcome Student!</h2>
    <p>Learn Python, HTML, CSS and Communication Skills.</p>
    <p>Career Options: Web Developer, Software Developer, Data Analyst.</p>
    <a href="/">Go to Home</a>
    </body>
    </html>
    """
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        users[email] = password

        return "<h1>Account Created Successfully!</h1><a href='/login'>Login Now</a>"

    return """
    <h1 style="color:#173b75;font-size:32px;">🎓 CareerPilot AI Login</h1>
    <p style="color:#2874c7;">Welcome Back, Student!</p>
    <form method="POST">
    <input type="email" name="email" placeholder="Email" required>
    <br><br>
    <input type="password" name="password" placeholder="Password" required>
    <br><br>
    <button type="submit">Sign Up</button>
    </form>
    """
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        if users.get(email) == password:
            return """
            <html>
            <head>
            <style>
            body {
                font-family: Arial;
                background: #eaf2ff;
                text-align: center;
                padding: 40px;
            }
            .card {
                background: white;
                padding: 35px;
                border-radius: 20px;
                max-width: 600px;
                margin: auto;
                box-shadow: 0 4px 15px #b5c9e8;
            }
            h1 { color: #173b75; }
            h2 { color: #2874c7; }
            .btn {
                display: block;
                background: #173b75;
                color: white;
                padding: 15px;
                margin: 18px auto;
                max-width: 220px;
                border-radius: 10px;
                text-decoration: none;
            }
            .btn:hover { background: #2874c7; }
            </style>
            </head>
            <body>
            <div class="card">
            <h1>CareerPilot AI</h1>
            <h2>Student Dashboard 🎓</h2>
            <p>Welcome! Your account login is successful.</p>
            <a class="btn" href="/">Create Resume</a>
            <a class="btn" href="/career">AI Career Guidance</a>
            <a class="btn" href="/skills">Student Skills Test</a>
            <a class="btn" href="/signup">Create New Account</a>
            </div>
            </body>
            </html>
            """
        else:
            return "<h2>Invalid Email or Password!</h2><a href='/login'>Try Again</a>"

    return """
    <h1>CareerPilot AI Login</h1>
    <form method="POST">
    <input type="email" name="email" placeholder="Email" required>
    <br><br>
    <input type="password" name="password" placeholder="Password" required>
    <br><br>
    <button type="submit">Login</button>
    </form>
    """
if __name__ == "__main__":
        app.run(debug=True)