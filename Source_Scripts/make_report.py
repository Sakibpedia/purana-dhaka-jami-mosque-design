"""Copy the plain text design report into the project root."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
src = os.path.join(HERE, "report_text.txt")
dst = os.path.join(ROOT, "Design_Report.md")
with open(src, encoding="utf-8") as f:
    text = f.read()
with open(dst, "w", encoding="utf-8") as f:
    f.write(text)
print("Design_Report.md written")
