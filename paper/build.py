"""Build the preprint files from paper.md: build/paper.docx and build/paper.pdf.

The figure list in paper.md is kept as text; in the built files each figure is embedded
after its caption. Requires pandoc; the PDF is printed by headless Google Chrome.
Run: python paper/build.py
"""
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "build"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
body { font-family: 'Times New Roman', serif; font-size: 11pt; line-height: 1.4; max-width: 17cm; margin: auto; }
h1 { font-size: 16pt; } h2 { font-size: 13pt; } h3 { font-size: 11.5pt; }
table { border-collapse: collapse; font-size: 9pt; margin: 0.6em 0; }
th, td { border-top: 1px solid #999; border-bottom: 1px solid #999; padding: 2px 5px; text-align: left; }
img { max-width: 100%; max-height: 21cm; display: block; margin: 0 auto; break-inside: avoid; page-break-inside: avoid; }
p:has(> img) { break-inside: avoid; page-break-inside: avoid; }
figure { break-inside: avoid; page-break-inside: avoid; margin: 1em 0; }
figcaption { font-size: 10pt; margin-top: 0.4em; }
tr { break-inside: avoid; page-break-inside: avoid; }
@page { size: A4; margin: 2cm; }
"""


def with_figures(md: str) -> str:
    def embed(m):
        line, num, name, caption = m.group(0), m.group(1), m.group(2), m.group(3)
        png = HERE / f"{name}.png"
        return f"\n![**Figure {num}.** {caption}]({png})\n" if png.exists() else line
    return re.sub(r"^- \*\*Figure (\d+)\*\* \(`(fig[^`]+)`\)\.\s*(.*)$", embed, md, flags=re.M)


def main():
    OUT.mkdir(exist_ok=True)
    md = with_figures((HERE / "paper.md").read_text())
    src = OUT / "paper_build.md"
    src.write_text(md)
    subprocess.run(["pandoc", str(src), "--columns=1000", "-o", str(OUT / "paper.docx")], check=True)
    css = OUT / "style.css"
    css.write_text(CSS)
    html = OUT / "paper.html"
    subprocess.run(["pandoc", str(src), "--columns=1000", "-s", "--embed-resources", "-c", str(css),
                    "--metadata", "pagetitle=Manuscript", "-o", str(html)], check=True)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT / 'paper.pdf'}", html.as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("built", OUT / "paper.docx", OUT / "paper.pdf")


if __name__ == "__main__":
    main()
