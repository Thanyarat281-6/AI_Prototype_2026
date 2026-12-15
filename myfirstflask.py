from flask import Flask, render_template

app = Flask(__name__)

# ------------------------------------------------------------------
# ข้อมูล CV  -> แก้ไขข้อมูลตรงนี้ที่เดียว หน้าเว็บจะอัปเดตเอง
# ค่าที่ขึ้นต้นด้วย [ ] คือ placeholder ให้แก้เป็นข้อมูลจริงของคุณ
# ------------------------------------------------------------------
CV = {
    "name": "Thanyarat",
    "initials": "T",
    "headline": "Statistics | AI Prototype | Data Science",
    "location": "Khon Kaen, Thailand",
    "connections": "500+",
    "followers": "[ ] followers",
    "contact": {
        "email": "[your.email@kku.ac.th]",
        "linkedin": "linkedin.com/in/[your-id]",
        "github": "github.com/[your-id]",
        "phone": "[+66 XX XXX XXXX]",
    },
    "about": (
        "Statistics student/researcher at the Department of Statistics, Khon Kaen University, "
        "with a passion for turning data into insight. I work on AI prototypes, data analysis "
        "and small web applications built with Python and Flask. "
        "[แก้ข้อความนี้ให้เป็นเรื่องราวของคุณ: ความสนใจ ทักษะเด่น และเป้าหมายอาชีพ]"
    ),
    "experience": [
        {
            "role": "AI Prototype Developer",
            "org": "Department of Statistics, Khon Kaen University",
            "period": "[2025] - Present",
            "place": "Khon Kaen, Thailand",
            "desc": [
                "Build AI prototypes and web applications with Python, Flask, HTML, CSS and JavaScript.",
                "[เพิ่มผลงาน/ตัวเลขที่วัดผลได้]",
            ],
        },
        {
            "role": "[Your Role / Internship]",
            "org": "[Company / Organization]",
            "period": "[Start] - [End]",
            "place": "[Location]",
            "desc": ["[Describe what you did and achieved]"],
        },
    ],
    "education": [
        {
            "school": "Khon Kaen University",
            "degree": "[Bachelor / Master / PhD] in Statistics",
            "period": "[Start] - [End]",
            "desc": "Department of Statistics, Faculty of Science",
        },
    ],
    "projects": [
        {"name": "myfirstflask", "desc": "First Flask web app: routes, templates and this CV page.", "tech": ["Python", "Flask"]},
        {"name": "AI Prototype", "desc": "[Describe your AI prototype project]", "tech": ["Python", "Machine Learning"]},
    ],
    "skills": [
        {"name": "Python", "group": "Programming", "level": 80},
        {"name": "Flask", "group": "Programming", "level": 65},
        {"name": "HTML / CSS", "group": "Programming", "level": 70},
        {"name": "JavaScript", "group": "Programming", "level": 55},
        {"name": "Statistics", "group": "Data", "level": 85},
        {"name": "Data Analysis", "group": "Data", "level": 80},
        {"name": "Machine Learning", "group": "Data", "level": 60},
        {"name": "R", "group": "Data", "level": 65},
    ],
    "languages": [
        {"name": "Thai", "level": "Native"},
        {"name": "English", "level": "Professional working proficiency"},
    ],
}


@app.route("/")  # หน้าแรก
def helloworld():
    return "Hello, World! Thanyarat"


@app.route("/aiprototype")
def hellokku():
    return """<h1>AI Prototype</h1> <h2>department at statistics, Khon Kaen University</h2>"""


@app.route("/ThanyaratCV")  # หน้า CV สไตล์ LinkedIn
def thanyarat_cv():
    return render_template("cv.html", cv=CV)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5005)
