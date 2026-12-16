"""
Shared presentation helpers for AI Interview Coach.
Only renders HTML/CSS components. Contains no interview or AI logic.
"""
import os
import re
import html
import streamlit as st


# ── Lucide-style outline icons (24x24, stroke) ─────────────────────────────
_ICONS = {
    "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/>',
    "file-text": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "upload": '<path d="M4 14.9A7 7 0 1 1 15.7 8h1.8a4.5 4.5 0 0 1 2.5 8.2"/><path d="M12 12v9"/><path d="m16 16-4-4-4 4"/>',
    "graduation-cap": '<path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
    "code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/>',
    "folder": '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    "briefcase": '<rect width="20" height="14" x="2" y="7" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
    "trending-up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    "check-circle": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/>',
    "lightbulb": '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    "bar-chart": '<line x1="12" x2="12" y1="20" y2="10"/><line x1="18" x2="18" y1="20" y2="4"/><line x1="6" x2="6" y1="20" y2="16"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "layers": '<path d="m12 2-10 5 10 5 10-5z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
    "git-branch": '<line x1="6" x2="6" y1="3" y2="15"/><circle cx="18" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M18 9a9 9 0 0 1-9 9"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "history": '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l4 2"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "sparkles": '<path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3Z"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "trophy": '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
    "sliders": '<line x1="4" x2="4" y1="21" y2="14"/><line x1="4" x2="4" y1="10" y2="3"/><line x1="12" x2="12" y1="21" y2="12"/><line x1="12" x2="12" y1="8" y2="3"/><line x1="20" x2="20" y1="21" y2="16"/><line x1="20" x2="20" y1="12" y2="3"/><line x1="2" x2="6" y1="14" y2="14"/><line x1="10" x2="14" y1="8" y2="8"/><line x1="18" x2="22" y1="16" y2="16"/>',
    "hash": '<line x1="4" x2="20" y1="9" y2="9"/><line x1="4" x2="20" y1="15" y2="15"/><line x1="10" x2="8" y1="3" y2="21"/><line x1="16" x2="14" y1="3" y2="21"/>',
}


def icon(name, size=20, color="currentColor"):
    inner = _ICONS.get(name, _ICONS["sparkles"])
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" '
        f'fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
        f'style="flex:none">{inner}</svg>'
    )




# ── CSS loader ─────────────────────────────────────────────────────────────

def load_css():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    css_path = os.path.join(root, "style.css")

    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as file:
            css = file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )
    else:
        st.error("style.css file not found!")


# ── Text helpers (always escape before putting text into HTML) ─────────────
def esc(text):
    return html.escape(str(text)).replace("$", "&#36;")


def fmt(text):
    s = esc(text)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s.replace("\n", "<br>")


def _strip_bullet(line):
    return re.sub(r"^[-•*]\s+", "", line)


def body(value):
    """Turn a string / list into paragraphs or a bullet list."""
    if isinstance(value, (list, tuple)):
        items = [i for i in value if str(i).strip()]
        if not items:
            return ""
        return "<ul>" + "".join(f"<li>{fmt(i)}</li>" for i in items) + "</ul>"
    text = str(value or "").strip()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        return ""
    if all(re.match(r"^[-•*]\s+", l) for l in lines):
        return "<ul>" + "".join(f"<li>{fmt(_strip_bullet(l))}</li>" for l in lines) + "</ul>"
    return "".join(f"<p>{fmt(l)}</p>" for l in lines)


def tags(items):
    return '<div class="tag-row">' + "".join(f'<span class="tag">{esc(i)}</span>' for i in items) + "</div>"


# ── Layout components ──────────────────────────────────────────────────────
def page_header(title, subtitle, icon_name):
    first, _, rest = title.partition(" ")
    st.markdown(
        f'<div class="hero"><div class="hero-icon">{icon(icon_name, 28, "#00E5FF")}</div>'
        f'<div><h1 class="hero-title"><span class="accent">{esc(first)}</span> {esc(rest)}</h1>'
        f'<p class="hero-sub">{esc(subtitle)}</p></div></div>',
        unsafe_allow_html=True,
    )


def section_heading(title, icon_name, number=None, small=False):
    num = f'<span class="num">{number}</span>' if number else ""
    cls = "section-title sm" if small else "section-title"
    st.markdown(
        f'<div class="{cls}">{num}{icon(icon_name, 24 if not small else 20, "#00E5FF")}<span>{esc(title)}</span></div>',
        unsafe_allow_html=True,
    )


def card(title, content_html, icon_name=None, variant=""):
    ic = icon(icon_name, 20) if icon_name else ""
    st.markdown(
        f'<div class="card {variant}"><div class="card-title">{ic}<span>{esc(title)}</span></div>{content_html}</div>',
        unsafe_allow_html=True,
    )


def info_card(message, icon_name="sparkles"):
    st.markdown(
        f'<div class="card muted">{icon(icon_name, 20, "#A78BFA")}<span>{esc(message)}</span></div>',
        unsafe_allow_html=True,
    )


def question_card(number_label, category, source, text):
    badges = f'<span class="badge cyan">{esc(number_label)}</span><span class="badge">{esc(category)}</span>'
    if source:
        badges += f'<span class="badge">Source: {esc(source)}</span>'
    st.markdown(
        f'<div class="card question"><div class="badge-row">{badges}</div>'
        f'<div class="question-text">{fmt(text)}</div></div>',
        unsafe_allow_html=True,
    )


def metric_card(label, value, icon_name):
    st.markdown(
        f'<div class="metric-card"><div class="metric-icon">{icon(icon_name, 22, "#00E5FF")}</div>'
        f'<div><div class="metric-label">{esc(label)}</div><div class="metric-value">{esc(value)}</div></div></div>',
        unsafe_allow_html=True,
    )


def history_row(index, text, score):
    st.markdown(
        f'<div class="history-row"><span class="q">Q{index}</span>'
        f'<span class="text">{fmt(text)}</span><span class="badge cyan">{esc(score)}/10</span></div>',
        unsafe_allow_html=True,
    )


# ── Score + evaluation ─────────────────────────────────────────────────────
def _num(score):
    try:
        return max(0.0, min(10.0, float(score)))
    except (TypeError, ValueError):
        return None


def score_panel(score):
    n = _num(score)
    pct = int((n or 0) * 10)
    shown = esc(score) if n is None else (str(int(n)) if n == int(n) else str(n))
    st.markdown(
        f'<div class="card score-card"><div class="ring" style="--pct:{pct}%">'
        f'<div class="ring-inner"><span class="score">{shown}</span></div></div>'
        f'<div class="score-label">Score</div><div class="score-sub">out of 10</div></div>',
        unsafe_allow_html=True,
    )


def render_evaluation(score, positive, improvements, sample, tip=None):
    left, right = st.columns([1, 2])
    with left:
        score_panel(score)
    with right:
        if body(positive):
            card("Positive Feedback", body(positive), "check-circle", "good")
        if body(improvements):
            card("Areas to Improve", body(improvements), "trending-up", "improve")
    if body(sample):
        card("Better Sample Answer", body(sample), "sparkles", "accent")
    if tip and body(tip):
        card("Coaching Tip", body(tip), "lightbulb", "accent")


_HDR = re.compile(r"^[^\w\n]*\s*(Strengths|Improvements|Better Answer|Coaching Tip)\s*:?\s*$", re.I | re.M)
_KEYS = {"strengths": "positive", "improvements": "improvements",
         "better answer": "sample", "coaching tip": "tip"}


def render_feedback_text(text):
    """Render the Interview Coach's text feedback (same format the prompt requests)."""
    matches = list(_HDR.finditer(text))
    score_match = re.search(r"Score:\s*(\d{1,2})/10", text)
    if not matches:
        card("AI Feedback", body(text), "sparkles", "accent")
        return
    parts = {}
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        parts[_KEYS[m.group(1).lower()]] = text[m.end():end].strip()
    render_evaluation(
        score_match.group(1) if score_match else "–",
        parts.get("positive", ""),
        parts.get("improvements", ""),
        parts.get("sample", ""),
        parts.get("tip"),
    )


# ── Resume analysis renderer (generic: does not assume key names) ──────────
_SECTION_ICONS = [
    ("language", "code"), ("program", "code"), ("skill", "cpu"),
    ("educat", "graduation-cap"), ("project", "folder"), ("intern", "briefcase"),
    ("experience", "briefcase"), ("certif", "award"), ("strength", "check-circle"),
    ("improv", "trending-up"), ("weak", "trending-up"), ("summary", "file-text"),
    ("name", "user"), ("contact", "user"),
]


def _label(key):
    return str(key).replace("_", " ").strip().title()


def _icon_for(key):
    k = str(key).lower()
    for needle, name in _SECTION_ICONS:
        if needle in k:
            return name
    return "sparkles"


def _variant_for(key):
    k = str(key).lower()
    if "strength" in k:
        return "good"
    if "improv" in k or "weak" in k:
        return "improve"
    return "accent"


def _is_empty(v):
    return v is None or v == "" or v == [] or v == {}


def _inline(v):
    if isinstance(v, (list, tuple)):
        return ", ".join(str(i) for i in v)
    return str(v)


def _value_html(value, variant):
    if isinstance(value, (list, tuple)):
        items = [i for i in value if not _is_empty(i)]
        if items and all(isinstance(i, (str, int, float)) for i in items):
            if variant == "accent" and all(len(str(i)) <= 40 for i in items):
                return tags(items)
            return body([str(i) for i in items])
        out = ""
        for i in items:
            if isinstance(i, dict):
                rows = "".join(
                    f"<p><strong>{esc(_label(k))}:</strong> {fmt(_inline(v))}</p>"
                    for k, v in i.items() if not _is_empty(v)
                )
                out += f'<div class="sub-item">{rows}</div>'
            else:
                out += body(str(i))
        return out
    if isinstance(value, dict):
        return "".join(
            f"<p><strong>{esc(_label(k))}:</strong> {fmt(_inline(v))}</p>"
            for k, v in value.items() if not _is_empty(v)
        )
    return body(str(value))


def render_analysis(data):
    if isinstance(data, dict):
        entries = [(k, v) for k, v in data.items() if not _is_empty(v)]
        cols = st.columns(2)
        for i, (key, value) in enumerate(entries):
            variant = _variant_for(key)
            with cols[i % 2]:
                card(_label(key), _value_html(value, variant), _icon_for(key), variant)
    else:
        card("Resume Analysis", _value_html(data, "accent"), "file-text", "accent")