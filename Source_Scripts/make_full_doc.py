"""Build a plain HTML view and PDF-ready text for the full building design document."""
import os, html

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
txt = open(os.path.join(ROOT, "Full_Building_Design.txt"), encoding="utf-8").read()
body = html.escape(txt)
out = """<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Full Building Design, Purana Dhaka Jami Mosque</title>
<style>body{font-family:Segoe UI,Arial,sans-serif;margin:40px;line-height:1.5;color:#222}
pre{font-family:inherit;font-size:14px;white-space:pre-wrap}</style></head>
<body><pre>""" + body + "</pre></body></html>"
with open(os.path.join(ROOT, "Full_Building_Design.html"), "w", encoding="utf-8") as f:
    f.write(out)
print("Full_Building_Design.html written")
