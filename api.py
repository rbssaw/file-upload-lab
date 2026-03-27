from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
FLAG = "ROOT-LAB-FLAG-12345"

HTML = """
<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="UTF-8">
<title>Root Lab - File Upload</title>
<style>
body { font-family: Arial; background:#111; color:#eee; padding:20px; }
h1 { color:#f39c12; }
.section { margin:20px 0; padding:15px; background:#222; border-radius:8px; }
.easy { border-left:5px solid green; }
.medium { border-left:5px solid orange; }
.hard { border-left:5px solid red; }
.files { margin-top:10px; }
input[type=file] { padding:5px; }
input[type=submit] { padding:5px 10px; background:#f39c12; border:none; color:#111; cursor:pointer; }
</style>
</head>
<body>
<h1>Root Lab - File Upload</h1>

<div class="section easy">
<h2>سهولة: Easy</h2>
<p>يمكنك رفع ملفات صور أو نصية بسيطة.</p>
<form action="/" method="POST" enctype="multipart/form-data">
<input type="file" name="file">
<input type="submit" value="Upload">
</form>
<p>{{ message }}</p>
</div>

<div class="section medium">
<h2>متوسط: Medium</h2>
<p>يمكنك رفع ملفات PHP و Python (اختبار ثغرة بسيطة).</p>
</div>

<div class="section hard">
<h2>صعب: Hard</h2>
<p>جرب رفع ملفات خبيثة مع القيود المحددة.</p>
</div>

<div class="section files">
<h2>ملفات تم رفعها:</h2>
<ul>
{% for f in files %}
<li><a href="{{ UPLOAD_FOLDER }}/{{ f }}" target="_blank">{{ f }}</a></li>
{% endfor %}
</ul>
</div>

<div class="section flag">
<h2>Flag</h2>
<p>{{ flag }}</p>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def index():
    message = ""
    if request.method == "POST":
        file = request.files.get("file")
        if file:
            filename = file.filename
            allowed_ext = ["jpg","png","gif","txt","php","py","html","js"]
            ext = filename.split(".")[-1].lower()
            if ext in allowed_ext:
                file.save(os.path.join(UPLOAD_FOLDER, filename))
                message = f"تم رفع الملف بنجاح: {filename}"
            else:
                message = "نوع الملف غير مسموح!"
    files = os.listdir(UPLOAD_FOLDER)
    return render_template_string(HTML, message=message, files=files, UPLOAD_FOLDER=UPLOAD_FOLDER, flag=FLAG)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
