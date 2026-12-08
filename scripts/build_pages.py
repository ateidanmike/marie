"""Build the shareable single-section pages from index.html.

Run after every change to index.html:  python3 scripts/build_pages.py
Writes work/index.html, about/index.html and case-studies/jishikie-254/index.html.
Each page is index.html with its own title, description and link-preview tags,
plus data-view/data-root on <html> so the page script shows only that section.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.marynasimiyu.co.ke/"
PAGES = {
    "work/": ("work", "Work | Mary Nasimiyu",
              "Social media campaigns, branding, event flyers and print by Mary Nasimiyu, creative designer in Nairobi."),
    "about/": ("about", "About | Mary Nasimiyu",
               "Mary Nasimiyu is a Nairobi creative designer and social media strategist. Experience, certifications and tools."),
    "case-studies/jishikie-254/": ("jishikie-254", "Jishikie 254 case study | Mary Nasimiyu",
                                   "How a trust-first content strategy and explainer video series helps Jishikie 254 sell land in Najile, Kajiado."),
}
SKIP = ("http:", "https:", "#", "mailto:", "tel:", "data:", "/", "$")

src = (ROOT / "index.html").read_text(encoding="utf-8")
for path, (view, title, desc) in PAGES.items():
    up = "../" * path.count("/")
    html = src.replace('<html lang="en">', f'<html lang="en" data-view="{view}" data-root="{up}">', 1)
    html = re.sub(r'\b(src|href|poster)="([^"]*)"',
                  lambda m: m.group(0) if m.group(2).startswith(SKIP) or not m.group(2) else f'{m.group(1)}="{up}{m.group(2)}"', html)
    html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1)
    for pat, val in ((r'(<meta name="description" content=")[^"]*', desc),
                     (r'(<meta property="og:title" content=")[^"]*', title),
                     (r'(<meta property="og:description" content=")[^"]*', desc),
                     (r'(<meta name="twitter:title" content=")[^"]*', title),
                     (r'(<meta name="twitter:description" content=")[^"]*', desc),
                     (r'(<meta property="og:url" content=")[^"]*', SITE + path),
                     (r'(<link rel="canonical" href=")[^"]*', SITE + path)):
        html = re.sub(pat, lambda m: m.group(1) + val, html, count=1)
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))
