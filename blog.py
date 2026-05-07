"""Markdown to HTML blog generator"""
import re
from pathlib import Path

BOLD = re.compile(r"\*\*(.+?)\*\*")
HEAD = re.compile(r"^(#{1,6})\s+(.+)$", re.M)

def md_to_html(text):
    text = HEAD.sub(lambda m: f"<h{len(m.group(1))}>{m.group(2)}</h{len(m.group(1))}>", text)
    text = BOLD.sub(r"<strong>\1</strong>", text)
    return text
