"""Markdown to HTML blog generator"""
import re
import sys
from pathlib import Path

HEAD = re.compile(r"^(#{1,6})\s+(.+)$", re.M)
BOLD = re.compile(r"\*\*(.+?)\*\*")
CODE = re.compile(r"`([^`]+)`")

def md_to_html(text):
    text = HEAD.sub(lambda m: f"<h{len(m.group(1))}>{m.group(2)}</h{len(m.group(1))}>", text)
    text = BOLD.sub(r"<strong>\1</strong>", text)
    text = CODE.sub(r"<code>\1</code>", text)
    return text

def render(post: Path, out: Path):
    html = "<html><body>" + md_to_html(post.read_text()) + "</body></html>"
    out.write_text(html)

if __name__ == "__main__":
    posts = Path(sys.argv[1])
    out = Path(sys.argv[2])
    out.mkdir(exist_ok=True)
    for md in posts.glob("*.md"):
        render(md, out / (md.stem + ".html"))
        print("rendered", md.name)
