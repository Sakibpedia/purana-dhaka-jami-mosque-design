"""Build a plain HTML view of the plain text design report."""
import os, html

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
src = os.path.join(ROOT, "Design_Report.md")
txt = open(src, encoding="utf-8").read()
body = html.escape(txt)
out = """<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Purana Dhaka Jami Mosque Design Report</title>
<style>body{font-family:Segoe UI,Arial,sans-serif;margin:40px;line-height:1.55;color:#222}
pre{font-family:inherit;font-size:15px;white-space:pre-wrap}</style></head>
<body><pre>""" + body + "</pre></body></html>"
with open(os.path.join(ROOT, "Design_Report.html"), "w", encoding="utf-8") as f:
    f.write(out)
print("HTML written")
