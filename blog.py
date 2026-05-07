"""Markdown to HTML blog generator"""
import re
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
