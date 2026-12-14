# Build the PDF CV from index.html (print styles).
#   python3 build-pdf.py            -> Volodymyr-Diadechko-CV.pdf (public, no phone, goes to the site)
#   python3 build-pdf.py --private  -> Volodymyr-Diadechko-CV-private.pdf (with phone, for applications)
# The phone number is read from the local file .phone (gitignored), so it never lands in the repo.
import pathlib, sys, weasyprint

root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8").replace('src="/', 'src="')
out = "Volodymyr-Diadechko-CV.pdf"

if "--private" in sys.argv:
    phone = (root / ".phone").read_text(encoding="utf-8").strip()
    tel = "".join(c for c in phone if c.isdigit() or c == "+")
    anchor = '<li><a href="mailto:'
    i = html.index(anchor)
    j = html.index("</li>", i) + len("</li>")
    html = html[:j] + f'\n            <li><a href="tel:{tel}">{phone}</a></li>' + html[j:]
    out = "Volodymyr-Diadechko-CV-private.pdf"

doc = weasyprint.HTML(string=html, base_url=str(root) + "/").render()
print(out, "pages:", len(doc.pages))
if len(doc.pages) != 1:
    sys.exit("ERROR: CV must be exactly 1 page")
doc.write_pdf(root / out)
