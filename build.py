import markdown, sys, pathlib
src = pathlib.Path(sys.argv[1]).read_text()
body = markdown.markdown(src, extensions=["tables", "toc"])
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mario Superstar Baseball stats glossary</title>
<style>
:root {{ --ink:#1d2433; --muted:#5b6475; --line:#d9dde5; --head:#eef1f6; --accent:#2f5d9e; }}
body {{ font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; color:var(--ink); max-width: 980px; margin: 2rem auto; padding: 0 1rem; line-height:1.5; }}
h1 {{ font-size:2rem; margin-bottom:.5rem; }}
h2 {{ margin-top:2.5rem; border-bottom:2px solid var(--line); padding-bottom:.3rem; }}
a {{ color:var(--accent); }}
table {{ border-collapse: collapse; width:100%; margin:1rem 0; font-size:.95rem; }}
th, td {{ border:1px solid var(--line); padding:.5rem .7rem; vertical-align:top; text-align:left; }}
th {{ background:var(--head); }}
td:first-child {{ font-weight:600; width:26%; }}
tr:nth-child(even) td {{ background:#fafbfd; }}
</style></head><body>
{body}
</body></html>
"""
pathlib.Path(sys.argv[2]).write_text(html)
