import os, re
from flask import Flask, render_template

app = Flask(__name__)

GALLERY_DIR  = os.path.join(app.static_folder, "images", "dorok")
IMAGE_EXTS   = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
EXCLUDE_KEYS = ["증명사진만", "사본"]
DOROK_PAGES  = {1, 2, 3, 4, 53, 54}   # 표지·작가노트·약력·발행정보

def page_num(filename):
    m = re.search(r'_(\d+)p', filename)
    return int(m.group(1)) if m else 999

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/gallery")
def gallery():
    images = []
    if os.path.isdir(GALLERY_DIR):
        for f in sorted(os.listdir(GALLERY_DIR)):
            if os.path.splitext(f)[1].lower() not in IMAGE_EXTS:
                continue
            if any(k in f for k in EXCLUDE_KEYS):
                continue
            p   = page_num(f)
            cat = "dorok" if p in DOROK_PAGES else "work"
            images.append({"path": f"images/dorok/{f}", "cat": cat})
    return render_template("gallery.html", images=images)

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
