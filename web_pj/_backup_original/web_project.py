# ===============================================================
#  PelNavPlan Web – หน้าโชว์โปรเจค + Dashboard ความคืบหน้า
#  รัน:  python web_project.py   แล้วเปิด  http://localhost:5003/
# ===============================================================
from flask import Flask, render_template, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False  # ให้ /api แสดงภาษาไทยอ่านได้


# ===============================================================
#  PelNavPlan – Dashboard ความคืบหน้าโครงงาน (ทำเป็นคู่)
#  อัปเดตงาน: แก้ status ใน PROJECT["tasks"] เป็น "done" / "doing" / "todo"
#  แล้วรีเฟรชหน้าเว็บ ตัวเลข % จะคำนวณใหม่เอง
# ===============================================================
PROJECT = {
    "name": "PelNavPlan",
    "title_th": "ระบบช่วยวางแผนและนำทางการผ่าตัดกระดูกเชิงกราน",
    "title_en": "Pelvic Surgery Planning & Navigation via X-ray–Fluoroscopy Image Registration",
    "org": "สาขาวิชาสถิติและวิทยาการข้อมูล คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น",
    "partner": "โรงพยาบาลขอนแก่น",
    "updated": "17 ธ.ค. 2569",
    "phase": "โปรเจค 2 – ทดลองวิธี Registration",
    "members": [
        {
            "id": "w",
            "name": "วิศรุต แสนบึง",
            "initial": "ว",
            "role": "Data Cleaning · Data Preparation · Web Developer",
        },
        {
            "id": "t",
            "name": "ธัญยรัต",          # TODO: ใส่ชื่อ-นามสกุลเพื่อนให้ถูกต้อง
            "initial": "ธ",
            "role": "Data Cleaning · Data Preparation · Modeling",
        },
    ],
    "data": [
        {"label": "เคสสำหรับพัฒนา/เลือกวิธี", "value": 200},
        {"label": "เคสสำหรับทดสอบ (หมอมาร์กจุด)", "value": 70},
        {"label": "ประเภทภาพ", "value": "X-ray + Fluoro"},
    ],
    # owner: "w" = วิศรุต, "t" = ธัญยรัต, "both" = ทำด้วยกัน, "team" = ทีม/อาจารย์/หมอ
    "tasks": [
        {"group": "เอกสาร & จริยธรรม", "title": "ได้รับรองจริยธรรมการวิจัยในมนุษย์", "owner": "team", "status": "done"},
        {"group": "เอกสาร & จริยธรรม", "title": "สอบเค้าโครงโครงงาน (โปรเจค 1)", "owner": "both", "status": "done"},
        {"group": "เอกสาร & จริยธรรม", "title": "แก้เล่มบทที่ 1–2 ตามความเห็นกรรมการ", "owner": "both", "status": "doing"},

        {"group": "ข้อมูล", "title": "คลีนข้อมูล: ปิดชื่อและ HN ผู้ป่วยบนภาพ X-ray / Fluoroscopy", "owner": "both", "status": "done"},
        {"group": "ข้อมูล", "title": "เตรียมข้อมูลรายเคส: export COCO 1.0 จาก CVAT + จัดโฟลเดอร์ xray / fluoroscopy", "owner": "both", "status": "done"},
        {"group": "ข้อมูล", "title": "แบ่งข้อมูล 200 เคสพัฒนา / 70 เคสทดสอบ", "owner": "both", "status": "done"},

        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "สร้างเว็บให้หมอมาร์กจุดคู่บน X-ray และ Fluoroscopy", "owner": "w", "status": "done"},
        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "ติดตั้งเว็บบนเครื่องแล็บ หมอเข้าผ่าน VPN มข.", "owner": "team", "status": "done"},
        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "ทีมมาร์กจุดเบื้องต้นครบทุกเคส", "owner": "both", "status": "done"},
        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "หมอตรวจยืนยัน/แก้ไขจุด (เน้นจุดบนเชิงกราน/acetabulum)", "owner": "team", "status": "doing"},

        {"group": "โมเดล Registration", "title": "รันวิธี I1–I2 (รันแล้ว 2 โมเดล)", "owner": "t", "status": "done"},
        {"group": "โมเดล Registration", "title": "รันโมเดลที่เหลือของกลุ่ม I", "owner": "t", "status": "todo"},
        {"group": "โมเดล Registration", "title": "รันวิธี D3 (deep learning)", "owner": "both", "status": "doing"},

        {"group": "ประเมินผล & สรุป", "title": "วัดผลแบบ keypoint detection / TRE บนชุดทดสอบ 70 เคส", "owner": "both", "status": "todo"},
        {"group": "ประเมินผล & สรุป", "title": "เปรียบเทียบวิธีและทดสอบทางสถิติ", "owner": "both", "status": "todo"},
        {"group": "ประเมินผล & สรุป", "title": "เขียนเล่มบทที่ 4–5 และนำเสนอโปรเจค 2", "owner": "both", "status": "todo"},
    ],
    "models": [
        {"code": "I1", "status": "done", "note": "รันเสร็จแล้ว"},
        {"code": "I2", "status": "done", "note": "รันเสร็จแล้ว"},
        {"code": "D3", "status": "doing", "note": "กำลังหาวิธีรันจากชีตเทียบงานวิจัย"},
        {"code": "อื่น ๆ", "status": "todo", "note": "ยังไม่ได้รัน"},
    ],
}


def project_summary(p):
    """คำนวณ % ความคืบหน้ารวม รายกลุ่ม และรายคน"""
    weight = {"done": 1, "doing": 0.5, "todo": 0}

    def pct(tasks):
        return round(100 * sum(weight[t["status"]] for t in tasks) / len(tasks)) if tasks else 0

    tasks = p["tasks"]
    groups = []
    for g in dict.fromkeys(t["group"] for t in tasks):   # รักษาลำดับกลุ่ม
        gt = [t for t in tasks if t["group"] == g]
        groups.append({"name": g, "pct": pct(gt), "tasks": gt})

    members = []
    for m in p["members"]:
        mine = [t for t in tasks if t["owner"] in (m["id"], "both")]
        members.append({**m, "pct": pct(mine),
                        "done": sum(t["status"] == "done" for t in mine), "total": len(mine)})

    count = {s: sum(t["status"] == s for t in tasks) for s in ("done", "doing", "todo")}
    return {"overall": pct(tasks), "count": count, "groups": groups, "members": members}


# ---------------------------------------------------------------
#  ข้อมูลสำหรับหน้าโชว์โปรเจค (สไตล์เดียวกับหน้าโปรเจครุ่นพี่)
#  TODO = ข้อมูลที่ต้องเติม/แก้ให้ตรงของจริง
# ---------------------------------------------------------------
SHOWCASE = {
    # TODO: แทนด้วยบทคัดย่อจริงจากเล่ม (Form 9) ได้เลย
    "abstract": (
        "การผ่าตัดกระดูกเชิงกรานต้องอาศัยภาพ Fluoroscopy ระหว่างผ่าตัดเพื่อช่วยนำทาง "
        "แต่การเทียบตำแหน่งกับภาพ X-ray ที่ใช้วางแผนก่อนผ่าตัดทำได้ยาก "
        "โครงงานนี้จึงพัฒนา PelNavPlan ระบบช่วยวางแผนและนำทางการผ่าตัดกระดูกเชิงกราน "
        "ด้วยการจับคู่ภาพ (Image Registration) ระหว่างภาพ X-ray และภาพ Fluoroscopy "
        "โดยใช้ข้อมูลผู้ป่วยจากโรงพยาบาลขอนแก่นซึ่งผ่านการรับรองจริยธรรมการวิจัยในมนุษย์ "
        "ข้อมูลทุกภาพผ่านการปิดชื่อและ HN ของผู้ป่วยก่อนนำมาใช้ แบ่งเป็น 200 รายสำหรับพัฒนาและเลือกวิธี "
        "และ 70 รายสำหรับทดสอบ ทีมได้เปรียบเทียบวิธี Registration หลายวิธี ทั้งกลุ่มวิธี I และวิธีการเรียนรู้เชิงลึก (D) "
        "และประเมินความแม่นยำด้วยค่า Target Registration Error (TRE) "
        "จากจุดอ้างอิงบนกระดูกเชิงกรานและ acetabulum ที่แพทย์ตรวจยืนยันผ่านเว็บมาร์กจุดที่ทีมพัฒนาขึ้น"
    ),
    "keywords": ["Image Registration", "Pelvic Surgery", "X-ray", "Fluoroscopy",
                 "Deep Learning", "TRE", "Keypoint"],
    # TODO: ใส่ลิงก์จริง (ปล่อย "#" ไว้ = ยังไม่มี)
    "links": [
        {"icon": "fa-solid fa-file-lines", "title": "Report", "desc": "เล่มรายงานโครงงานฉบับเต็ม", "url": "#"},
        {"icon": "fa-solid fa-crosshairs", "title": "Keypoint Marking Web", "desc": "เว็บให้แพทย์มาร์กจุดวัด TRE", "url": "#"},
        {"icon": "fa-brands fa-github", "title": "Source Code", "desc": "โค้ดของโปรเจคบน GitHub", "url": "#"},
        {"icon": "fa-solid fa-chart-line", "title": "Progress Dashboard", "desc": "ดูความคืบหน้าแบบละเอียด", "url": "/dashboard"},
    ],
    # photo: ใส่ไฟล์รูปไว้ที่ static/img/ แล้วใส่ชื่อไฟล์ เช่น "witsarut.jpg" (ถ้าไม่มีรูปจะแสดงตัวอักษรแทน)
    "team": [
        {"role": "Student", "name": "วิศรุต แสนบึง", "initial": "ว", "photo": "witsarut.jpg", "github": "#",
         "duty": "Data Cleaning · Data Preparation · Keypoint Web"},
        {"role": "Student", "name": "ธัญยรัต", "initial": "ธ", "photo": "friend.jpg", "github": "#",       # TODO: ชื่อ-นามสกุลเพื่อน
         "duty": "Data Cleaning · Data Preparation · Modeling"},
        {"role": "Project Advisor", "name": "อาจารย์ที่ปรึกษา", "initial": "อ", "photo": "advisor.jpg", "github": None,  # TODO
         "duty": "สาขาวิชาสถิติ มหาวิทยาลัยขอนแก่น"},
        {"role": "Co-Advisor", "name": "แพทย์ที่ปรึกษาร่วม", "initial": "พ", "photo": "doctor.jpg", "github": None,     # TODO
         "duty": "โรงพยาบาลขอนแก่น"},
    ],
    "workflow": [
        {"icon": "fa-solid fa-hospital", "title": "Data Collection",
         "desc": "รวบรวมภาพ X-ray และ Fluoroscopy ของผู้ป่วยจากโรงพยาบาลขอนแก่น หลังได้รับรองจริยธรรม", "status": "done"},
        {"icon": "fa-solid fa-user-shield", "title": "Anonymization",
         "desc": "ปิดชื่อและ HN ผู้ป่วยบนภาพทุกเคส ก่อนนำไปใช้ขั้นต่อไป", "status": "done"},
        {"icon": "fa-solid fa-draw-polygon", "title": "Annotation & Prep",
         "desc": "Export COCO 1.0 จาก CVAT จัดโฟลเดอร์รายเคส (xray / fluoroscopy) แบ่ง 200 / 70 เคส", "status": "done"},
        {"icon": "fa-solid fa-layer-group", "title": "Registration Models",
         "desc": "เปรียบเทียบวิธี I1, I2 (รันแล้ว) และ D3 วิธีเรียนรู้เชิงลึก (กำลังทำ)", "status": "doing"},
        {"icon": "fa-solid fa-crosshairs", "title": "Keypoint Marking",
         "desc": "ทีมมาร์กจุดคู่ครบทุกเคส แพทย์ตรวจยืนยัน/แก้ไขผ่านเว็บบนเซิร์ฟเวอร์แล็บ", "status": "doing"},
        {"icon": "fa-solid fa-bullseye", "title": "Evaluation (TRE)",
         "desc": "วัดความแม่นยำแบบ keypoint detection / TRE บนชุดทดสอบ 70 เคส และเปรียบเทียบเชิงสถิติ", "status": "todo"},
    ],
    "activities": [
        {"icon": "fa-solid fa-shield-heart", "title": "Ethics Approval", "sub": "ได้รับรองจริยธรรมการวิจัยในมนุษย์"},
        {"icon": "fa-solid fa-person-chalkboard", "title": "Proposal Defense", "sub": "สอบเค้าโครงโครงงาน (โปรเจค 1)"},
        {"icon": "fa-solid fa-server", "title": "Web Deployment", "sub": "ติดตั้งเว็บมาร์กจุดบนเครื่องแล็บ เข้าผ่าน VPN มข."},
        {"icon": "fa-solid fa-location-dot", "title": "Keypoints Complete", "sub": "ทีมมาร์กจุดเบื้องต้นครบทุกเคส"},
        {"icon": "fa-solid fa-microchip", "title": "First Models", "sub": "รันวิธี I1–I2 สำเร็จ 2 โมเดล"},
    ],
}


@app.route("/")  # หน้าโชว์โปรเจค
def home():
    return render_template("index.html", p=PROJECT, sc=SHOWCASE, s=project_summary(PROJECT))


@app.route("/dashboard")  # บอร์ดความคืบหน้าแบบละเอียด
def dashboard():
    return render_template("dashboard.html", p=PROJECT, s=project_summary(PROJECT))


@app.route("/api")  # ข้อมูลทั้งหมดเป็น JSON
def api():
    return jsonify({**PROJECT, "showcase": SHOWCASE, "summary": project_summary(PROJECT)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5003)
