# ===============================================================
#  PelNavPlan Web – หน้าโชว์โปรเจค + Dashboard ความคืบหน้า
#  รัน:  pip install flask
#        python web_project.py   แล้วเปิด  http://localhost:5003/
#
#  โครงหน้าเว็บ (Layout)
#  ─ หน้าแรก "/"  ────────────────────────────────────────────────
#    1. Hero         ชื่อโปรเจค PelNavPlan + ชื่อไทย/อังกฤษ + หน่วยงาน
#    2. Team         สมาชิก 4 คน (นักศึกษา 2 + อาจารย์ที่ปรึกษา 2)
#    3. Abstract     บทคัดย่อ + คำสำคัญ
#    4. Progress     สรุปความคืบหน้าแบบย่อ + ปุ่มไปหน้า Dashboard
#    5. Workflow     6 ขั้นตอน กดแต่ละขั้นเพื่อเปิดหน้ารายละเอียด
#    6. Activities & Achievements  ผลงานแข่งขัน (รูป + รายละเอียด) + กิจกรรม
#  ─ หน้า Dashboard "/dashboard"  ───────────────────────────────
#    แถบเมนูซ้าย │ KPI (% รวม, งานเสร็จ/กำลังทำ/ยังไม่เริ่ม, วันเริ่ม-สิ้นสุด)
#                │ Gantt chart (กดแท่งเพื่อดูรายละเอียดงาน)
#                │ ความคืบหน้ารายส่วน │ รายคน │ สถานะโมเดล
#                │ ตารางงานทั้งหมด (กรองตามคน/สถานะ)
# ===============================================================
from datetime import date
from flask import Flask, render_template, jsonify, abort

# โฟลเดอร์เทมเพลตของโปรเจคชื่อ "template" (ไม่มี s) จึงต้องบอก Flask
app = Flask(__name__, template_folder="template", static_folder="static")
app.json.ensure_ascii = False  # ให้ /api แสดงภาษาไทยอ่านได้


# ===============================================================
#  ข้อมูลโครงงาน
#  อัปเดตงาน: แก้ status เป็น "done" / "doing" / "todo"
#             แก้ start / end (ปี ค.ศ. รูปแบบ YYYY-MM-DD)
#             progress (0–100) ใส่เฉพาะงานที่กำลังทำ ถ้าไม่ใส่จะนับ 50%
#  แล้วรีเฟรชหน้าเว็บ ตัวเลข % และ Gantt chart จะคำนวณใหม่เอง
# ===============================================================
PROJECT = {
    "name": "PelNavPlan",
    "title_th": "ปัญญาประดิษฐ์สำหรับนำทางและวางแผนการผ่าตัดกระดูกเชิงกรานอย่างแม่นยำ",
    "title_en": "AI for Precision Pelvic Surgical Navigation and Planning System",
    "org": "สาขาวิชาสถิติและวิทยาการข้อมูล คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น",
    "partner": "โรงพยาบาลขอนแก่น",
    "updated": "17 ธ.ค. 2569",
    "today": "2026-12-17",          # วันที่ใช้วาดเส้น "วันนี้" ใน Gantt (ลบออกเพื่อใช้วันที่จริงของเครื่อง)
    "phase": "โปรเจค 2 – ทดลองวิธี Registration",
    "members": [
        {"id": "w", "name": "นายวิศรุต แสนบึง", "short": "วิศรุต", "initial": "ว",
         "role": "Data Cleaning · Data Preparation · Web Developer"},
        {"id": "t", "name": "นางสาวธัญยรัตน์ สักการี", "short": "ธัญยรัตน์", "initial": "ธ",
         "role": "Data Cleaning · Data Preparation · Modeling"},
    ],
    "data": [
        {"label": "เคสสำหรับพัฒนา/เลือกวิธี", "value": 200, "icon": "fa-solid fa-database"},
        {"label": "เคสสำหรับทดสอบ (หมอมาร์กจุด)", "value": 70, "icon": "fa-solid fa-vial-circle-check"},
        {"label": "ประเภทภาพ", "value": "X-ray + Fluoro", "icon": "fa-solid fa-x-ray"},
    ],
    # owner: "w" = วิศรุต, "t" = ธัญยรัตน์, "both" = ทำด้วยกัน, "team" = ทีม/อาจารย์/หมอ
    # TODO: วันที่ start / end ด้านล่างเป็น "ค่าประมาณ" ให้แก้ให้ตรงแผนจริง
    "tasks": [
        {"group": "เอกสาร & จริยธรรม", "title": "ได้รับรองจริยธรรมการวิจัยในมนุษย์", "owner": "team", "status": "done",
         "start": "2025-11-01", "end": "2026-01-31", "note": "ยื่นขอรับรองกับคณะกรรมการจริยธรรมการวิจัยในมนุษย์ มข."},
        {"group": "เอกสาร & จริยธรรม", "title": "สอบเค้าโครงโครงงาน (โปรเจค 1)", "owner": "both", "status": "done",
         "start": "2026-02-01", "end": "2026-05-15", "note": "นำเสนอเค้าโครงและแผนการทดลองต่อกรรมการ"},
        {"group": "เอกสาร & จริยธรรม", "title": "แก้เล่มบทที่ 1–2 ตามความเห็นกรรมการ", "owner": "both", "status": "doing",
         "start": "2026-11-15", "end": "2027-01-15", "progress": 60, "note": "ปรับบทนำและทบทวนวรรณกรรมตามคอมเมนต์"},

        {"group": "ข้อมูล", "title": "คลีนข้อมูล: ปิดชื่อและ HN ผู้ป่วยบนภาพ X-ray / Fluoroscopy", "owner": "both", "status": "done",
         "start": "2026-01-15", "end": "2026-03-31", "note": "ทำ anonymization ทุกภาพก่อนนำไปใช้"},
        {"group": "ข้อมูล", "title": "เตรียมข้อมูลรายเคส: export COCO 1.0 จาก CVAT + จัดโฟลเดอร์ xray / fluoroscopy", "owner": "both", "status": "done",
         "start": "2026-04-01", "end": "2026-06-30", "note": "จัดโครงสร้างโฟลเดอร์รายเคสให้พร้อมรันโมเดล"},
        {"group": "ข้อมูล", "title": "แบ่งข้อมูล 200 เคสพัฒนา / 70 เคสทดสอบ", "owner": "both", "status": "done",
         "start": "2026-07-01", "end": "2026-07-31", "note": "ชุดทดสอบ 70 เคสใช้วัด TRE จากจุดที่แพทย์ยืนยัน"},

        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "สร้างเว็บให้หมอมาร์กจุดคู่บน X-ray และ Fluoroscopy", "owner": "w", "status": "done",
         "start": "2026-07-15", "end": "2026-09-15", "note": "เว็บมาร์ก keypoint คู่ระหว่างสองภาพ"},
        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "ติดตั้งเว็บบนเครื่องแล็บ หมอเข้าผ่าน VPN มข.", "owner": "team", "status": "done",
         "start": "2026-09-01", "end": "2026-09-30", "note": "Deploy บนเซิร์ฟเวอร์แล็บ เข้าถึงผ่าน VPN มหาวิทยาลัย"},
        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "ทีมมาร์กจุดเบื้องต้นครบทุกเคส", "owner": "both", "status": "done",
         "start": "2026-09-15", "end": "2026-11-15", "note": "มาร์กจุดเบื้องต้นก่อนส่งให้แพทย์ตรวจ"},
        {"group": "เว็บมาร์กจุด (วัด TRE)", "title": "หมอตรวจยืนยัน/แก้ไขจุด (เน้นจุดบนเชิงกราน/acetabulum)", "owner": "team", "status": "doing",
         "start": "2026-11-01", "end": "2027-01-15", "progress": 50, "note": "แพทย์ตรวจและแก้ไขตำแหน่งจุดอ้างอิง"},

        {"group": "โมเดล Registration", "title": "รันวิธี I1–I2 (รันแล้ว 2 โมเดล)", "owner": "t", "status": "done",
         "start": "2026-10-01", "end": "2026-11-30", "note": "ได้ผลลัพธ์เบื้องต้นจาก 2 วิธีแรก"},
        {"group": "โมเดล Registration", "title": "รันโมเดลที่เหลือของกลุ่ม I", "owner": "t", "status": "todo",
         "start": "2027-01-01", "end": "2027-02-15", "note": "รันวิธีที่เหลือในกลุ่ม I ให้ครบ"},
        {"group": "โมเดล Registration", "title": "รันวิธี D3 (deep learning)", "owner": "both", "status": "doing",
         "start": "2026-12-01", "end": "2027-02-28", "progress": 30, "note": "กำลังหาวิธีรันจากชีตเทียบงานวิจัย"},

        {"group": "ประเมินผล & สรุป", "title": "วัดผลแบบ keypoint detection / TRE บนชุดทดสอบ 70 เคส", "owner": "both", "status": "todo",
         "start": "2027-02-01", "end": "2027-03-15", "note": "คำนวณ Target Registration Error ของทุกวิธี"},
        {"group": "ประเมินผล & สรุป", "title": "เปรียบเทียบวิธีและทดสอบทางสถิติ", "owner": "both", "status": "todo",
         "start": "2027-03-01", "end": "2027-03-31", "note": "เปรียบเทียบความแม่นยำระหว่างวิธีด้วยสถิติ"},
        {"group": "ประเมินผล & สรุป", "title": "เขียนเล่มบทที่ 4–5 และนำเสนอโปรเจค 2", "owner": "both", "status": "todo",
         "start": "2027-03-15", "end": "2027-04-30", "note": "สรุปผลและนำเสนอโปรเจค 2"},
    ],
    "models": [
        {"code": "I1", "status": "done", "note": "รันเสร็จแล้ว"},
        {"code": "I2", "status": "done", "note": "รันเสร็จแล้ว"},
        {"code": "D3", "status": "doing", "note": "กำลังหาวิธีรันจากชีตเทียบงานวิจัย"},
        {"code": "อื่น ๆ", "status": "todo", "note": "ยังไม่ได้รัน"},
    ],
}

WEIGHT = {"done": 1, "doing": 0.5, "todo": 0}


def task_pct(t):
    """% ของงานหนึ่งชิ้น (งานที่กำลังทำใช้ค่า progress ถ้ามี)"""
    if t["status"] == "doing" and "progress" in t:
        return t["progress"]
    return round(100 * WEIGHT[t["status"]])


def project_summary(p):
    """คำนวณ % ความคืบหน้ารวม รายกลุ่ม รายคน และช่วงเวลาโครงงาน"""
    def pct(tasks):
        return round(sum(task_pct(t) for t in tasks) / len(tasks)) if tasks else 0

    tasks = p["tasks"]
    groups = []
    for g in dict.fromkeys(t["group"] for t in tasks):   # รักษาลำดับกลุ่ม
        gt = [t for t in tasks if t["group"] == g]
        groups.append({"name": g, "pct": pct(gt), "tasks": gt,
                       "start": min(t["start"] for t in gt), "end": max(t["end"] for t in gt)})

    members = []
    for m in p["members"]:
        mine = [t for t in tasks if t["owner"] in (m["id"], "both")]
        members.append({**m, "pct": pct(mine),
                        "done": sum(t["status"] == "done" for t in mine), "total": len(mine)})

    start, end = min(t["start"] for t in tasks), max(t["end"] for t in tasks)
    today = date.fromisoformat(p.get("today") or date.today().isoformat())
    d0, d1 = date.fromisoformat(start), date.fromisoformat(end)
    count = {s: sum(t["status"] == s for t in tasks) for s in ("done", "doing", "todo")}
    return {
        "overall": pct(tasks), "count": count, "groups": groups, "members": members,
        "start": start, "end": end, "today": today.isoformat(),
        "days_total": (d1 - d0).days, "days_left": max(0, (d1 - today).days),
        "time_pct": min(100, max(0, round(100 * (today - d0).days / max(1, (d1 - d0).days)))),
    }


# ---------------------------------------------------------------
#  ข้อมูลสำหรับหน้าโชว์โปรเจค
#  TODO = ข้อมูลที่ต้องเติม/แก้ให้ตรงของจริง
# ---------------------------------------------------------------
SHOWCASE = {
    # TODO: แทนด้วยบทคัดย่อจริงจากเล่ม (Form 9) ได้เลย
    "abstract": (
        "การผ่าตัดกระดูกเชิงกรานต้องอาศัยภาพ Fluoroscopy ระหว่างผ่าตัดเพื่อช่วยนำทาง "
        "แต่การเทียบตำแหน่งกับภาพ X-ray ที่ใช้วางแผนก่อนผ่าตัดทำได้ยาก "
        "โครงงานนี้จึงพัฒนา PelNavPlan ปัญญาประดิษฐ์สำหรับนำทางและวางแผนการผ่าตัดกระดูกเชิงกรานอย่างแม่นยำ "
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
        {"icon": "fa-solid fa-chart-line", "title": "Progress Dashboard", "desc": "ดูความคืบหน้าและ Gantt chart", "url": "/dashboard"},
    ],
    # photo: ไฟล์อยู่ที่ static/img/web/
    "team": [
        {"role": "Student", "name": "นายวิศรุต แสนบึง", "photo": "m_witsarut.jpg", "github": "#",
         "duty": "Data Cleaning · Data Preparation · Keypoint Web"},
        {"role": "Student", "name": "นางสาวธัญยรัตน์ สักการี", "photo": "m_thanyarat.jpg", "github": "#",
         "duty": "Data Cleaning · Data Preparation · Modeling"},
        {"role": "Project Advisor", "name": "รศ.ดร.ธนพงศ์ อินทระ", "photo": "m_thanapong.jpg", "github": None,
         "duty": "อาจารย์ที่ปรึกษา · สาขาวิชาสถิติและวิทยาการข้อมูล มข."},
        {"role": "Co-Advisor", "name": "ผศ.พิเศษ นพ.วันจักร พงษ์สมัครไทย", "photo": "m_wanjak.jpg", "github": None,
         "duty": "แพทย์ที่ปรึกษาร่วม · โรงพยาบาลขอนแก่น"},
    ],
    # workflow 6 ขั้นเดิม + รายละเอียดสำหรับหน้า detail (group = กลุ่มงานใน PROJECT["tasks"] ที่เกี่ยวข้อง)
    "workflow": [
        {"icon": "fa-solid fa-hospital", "title": "Data Collection", "title_th": "เก็บรวบรวมข้อมูล",
         "desc": "รวบรวมภาพ X-ray และ Fluoroscopy ของผู้ป่วยจากโรงพยาบาลขอนแก่น หลังได้รับรองจริยธรรม", "status": "done",
         "steps": ["ยื่นขอรับรองจริยธรรมการวิจัยในมนุษย์", "ประสานงานกับโรงพยาบาลขอนแก่นเพื่อขอข้อมูลภาพ",
                   "รวบรวมภาพ X-ray ก่อนผ่าตัดและภาพ Fluoroscopy ระหว่างผ่าตัดของผู้ป่วยแต่ละราย"],
         "tools": ["PACS โรงพยาบาล", "DICOM / JPG"], "output": "ชุดภาพ X-ray + Fluoroscopy รายผู้ป่วย",
         "groups": ["เอกสาร & จริยธรรม"]},
        {"icon": "fa-solid fa-user-shield", "title": "Anonymization", "title_th": "ปกปิดข้อมูลผู้ป่วย",
         "desc": "ปิดชื่อและ HN ผู้ป่วยบนภาพทุกเคส ก่อนนำไปใช้ขั้นต่อไป", "status": "done",
         "steps": ["ตรวจหาตำแหน่งชื่อและ HN ที่ติดมากับภาพ", "ปิดทับข้อมูลระบุตัวตนในทุกภาพ",
                   "สุ่มตรวจซ้ำว่าไม่มีข้อมูลหลุด"],
         "tools": ["Python", "OpenCV", "Pillow"], "output": "ภาพที่ไม่มีข้อมูลระบุตัวตนผู้ป่วย",
         "groups": ["ข้อมูล"]},
        {"icon": "fa-solid fa-draw-polygon", "title": "Annotation & Prep", "title_th": "ทำ Annotation และเตรียมข้อมูล",
         "desc": "Export COCO 1.0 จาก CVAT จัดโฟลเดอร์รายเคส (xray / fluoroscopy) แบ่ง 200 / 70 เคส", "status": "done",
         "steps": ["ทำ annotation บน CVAT", "Export เป็นรูปแบบ COCO 1.0",
                   "จัดโฟลเดอร์รายเคสแยก xray / fluoroscopy", "แบ่งข้อมูล 200 เคสพัฒนา และ 70 เคสทดสอบ"],
         "tools": ["CVAT", "COCO 1.0", "Python"], "output": "Dataset พร้อมใช้ 270 เคส",
         "groups": ["ข้อมูล"]},
        {"icon": "fa-solid fa-layer-group", "title": "Registration Models", "title_th": "ทดลองโมเดล Registration",
         "desc": "เปรียบเทียบวิธี I1, I2 (รันแล้ว) และ D3 วิธีเรียนรู้เชิงลึก (กำลังทำ)", "status": "doing",
         "steps": ["รันวิธีกลุ่ม I (I1, I2 เสร็จแล้ว)", "รันวิธีที่เหลือของกลุ่ม I",
                   "รันวิธี D3 แบบ deep learning", "เก็บผลลัพธ์การจับคู่ภาพของแต่ละวิธี"],
         "tools": ["Python", "PyTorch", "Image Registration"], "output": "ภาพที่จับคู่แล้วจากแต่ละวิธี",
         "groups": ["โมเดล Registration"]},
        {"icon": "fa-solid fa-crosshairs", "title": "Keypoint Marking", "title_th": "มาร์กจุดอ้างอิง",
         "desc": "ทีมมาร์กจุดคู่ครบทุกเคส แพทย์ตรวจยืนยัน/แก้ไขผ่านเว็บบนเซิร์ฟเวอร์แล็บ", "status": "doing",
         "steps": ["พัฒนาเว็บสำหรับมาร์กจุดคู่บน X-ray และ Fluoroscopy", "ติดตั้งบนเครื่องแล็บ เข้าผ่าน VPN มข.",
                   "ทีมมาร์กจุดเบื้องต้นครบทุกเคส", "แพทย์ตรวจยืนยัน/แก้ไขจุดบนเชิงกรานและ acetabulum"],
         "tools": ["Flask", "JavaScript", "VPN มข."], "output": "จุดอ้างอิงที่แพทย์ยืนยันสำหรับวัด TRE",
         "groups": ["เว็บมาร์กจุด (วัด TRE)"]},
        {"icon": "fa-solid fa-bullseye", "title": "Evaluation (TRE)", "title_th": "ประเมินผลความแม่นยำ",
         "desc": "วัดความแม่นยำแบบ keypoint detection / TRE บนชุดทดสอบ 70 เคส และเปรียบเทียบเชิงสถิติ", "status": "todo",
         "steps": ["คำนวณ TRE ของแต่ละวิธีบนชุดทดสอบ 70 เคส", "เปรียบเทียบวิธีด้วยการทดสอบทางสถิติ",
                   "สรุปผลและเขียนเล่มบทที่ 4–5"],
         "tools": ["Python", "SciPy / statsmodels"], "output": "ตารางเปรียบเทียบความแม่นยำและข้อสรุป",
         "groups": ["ประเมินผล & สรุป"]},
    ],
    # ผลงานการแข่งขัน: รายละเอียดอ่านจากป้ายรางวัลในรูป
    # TODO: เติมช่องที่เขียนว่า "รอข้อมูล" และแก้ desc ให้ตรงเรื่องจริง
    "achievements": [
        {"title": "KU MedAI Innovation Challenge 2026",
         "award": "รางวัลรองชนะเลิศอันดับ 2", "prize": "3,000 บาท", "level": "ระดับปริญญาตรี",
         "category": "การแข่งขันนำเสนอผลงาน", "date": "7 มีนาคม 2569",
         "venue": "คณะวิทยาศาสตร์ มหาวิทยาลัยเกษตรศาสตร์",
         "organizer": "มหาวิทยาลัยเกษตรศาสตร์",
         "desc": "นำเสนอผลงาน PelNavPlan ในเวทีนวัตกรรม AI ทางการแพทย์ระดับปริญญาตรี และได้รับรางวัลรองชนะเลิศอันดับ 2",
         "photos": ["ku_award.jpg", "ku_group.jpg"], "tier": "silver"},
        {"title": "STI Inventions Contest 2026",
         "award": "รางวัลชมเชย", "prize": "5,000 บาท", "level": "ระดับภูมิภาค ภาคตะวันออกเฉียงเหนือ",
         "category": "การประกวดสิ่งประดิษฐ์คิดค้นทางวิทยาศาสตร์ เทคโนโลยีและนวัตกรรม ระดับอาชีวศึกษาและอุดมศึกษา ประจำปี 2569",
         "date": "18 สิงหาคม 2569", "venue": "รอข้อมูลสถานที่จัดงาน",
         "organizer": "รอข้อมูลผู้จัดงาน",  # TODO: ใส่ชื่อหน่วยงานผู้จัด
         "desc": "นำเสนอต้นแบบ PelNavPlan ต่อคณะกรรมการ พร้อมจัดบูธสาธิตระบบ ได้รับรางวัลชมเชยระดับภาคตะวันออกเฉียงเหนือ",
         "photos": ["sti_award.jpg", "sti_booth.jpg", "sti_pitch.jpg", "sti_team.jpg"], "tier": "bronze"},
        {"title": "The 28th National Software Contest (NSC 2026)",
         "award": "ผ่านการคัดเลือกรอบภาคตะวันออกเฉียงเหนือ",   # TODO: ยืนยันผลรางวัล/ประเภททุน
         "prize": "2,000 บาท", "level": "รอบภาคตะวันออกเฉียงเหนือ",
         "category": "การแข่งขันพัฒนาโปรแกรมคอมพิวเตอร์แห่งประเทศไทย ครั้งที่ 28",
         "date": "รอข้อมูลวันที่", "venue": "อุทยานวิทยาศาสตร์ภูมิภาค ภาคตะวันออกเฉียงเหนือ 1",
         "organizer": "สำนักงานพัฒนาวิทยาศาสตร์และเทคโนโลยีแห่งชาติ (สวทช.)",
         "desc": "ร่วมแข่งขันรอบภาคตะวันออกเฉียงเหนือ พร้อมสาธิตระบบ PelNavPlan บนบูธ",
         "photos": ["nsc_award.jpg", "nsc_booth.jpg"], "tier": "teal", "cover_pos": "center 70%"},
    ],
    "activities": [
        {"icon": "fa-solid fa-people-group", "title": "รวมตัวทีมครั้งแรก", "sub": "ประชุมทีมกับอาจารย์ที่ปรึกษาและแพทย์", "photo": "first_meeting.jpg"},
        {"icon": "fa-solid fa-shield-heart", "title": "Ethics Approval", "sub": "ได้รับรองจริยธรรมการวิจัยในมนุษย์"},
        {"icon": "fa-solid fa-person-chalkboard", "title": "Proposal Defense", "sub": "สอบเค้าโครงโครงงาน (โปรเจค 1)"},
        {"icon": "fa-solid fa-server", "title": "Web Deployment", "sub": "ติดตั้งเว็บมาร์กจุดบนเครื่องแล็บ เข้าผ่าน VPN มข."},
        {"icon": "fa-solid fa-location-dot", "title": "Keypoints Complete", "sub": "ทีมมาร์กจุดเบื้องต้นครบทุกเคส"},
        {"icon": "fa-solid fa-microchip", "title": "First Models", "sub": "รันวิธี I1–I2 สำเร็จ 2 โมเดล"},
    ],
}


def workflow_with_tasks():
    """แนบงานที่เกี่ยวข้อง (พร้อมวันที่) ให้แต่ละขั้นของ workflow"""
    out = []
    for w in SHOWCASE["workflow"]:
        tasks = [t for t in PROJECT["tasks"] if t["group"] in w["groups"]]
        out.append({**w, "tasks": tasks,
                    "start": min((t["start"] for t in tasks), default=None),
                    "end": max((t["end"] for t in tasks), default=None)})
    return out


@app.route("/")  # หน้าโชว์โปรเจค
def home():
    return render_template("index.html", p=PROJECT, sc=SHOWCASE,
                           wf=workflow_with_tasks(), s=project_summary(PROJECT))


@app.route("/workflow/<int:n>")  # หน้ารายละเอียดของแต่ละขั้น (1–6)
def workflow_step(n):
    wf = workflow_with_tasks()
    if not 1 <= n <= len(wf):
        abort(404)
    return render_template("workflow.html", p=PROJECT, wf=wf, w=wf[n - 1], n=n)


@app.route("/dashboard")  # บอร์ดความคืบหน้าแบบละเอียด
def dashboard():
    tasks = [{**t, "pct": task_pct(t)} for t in PROJECT["tasks"]]
    return render_template("dashboard.html", p=PROJECT, tasks=tasks, s=project_summary(PROJECT))


@app.route("/api")  # ข้อมูลทั้งหมดเป็น JSON
def api():
    return jsonify({**PROJECT, "showcase": SHOWCASE, "summary": project_summary(PROJECT)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5003)
