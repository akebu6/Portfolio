import streamlit as st

CUSTOM_CSS = """
<style>
.block-container {
    padding-top: 2.0rem !important;
    padding-bottom: 3.0rem !important;
    max-width: 1180px;
}
.stApp {
    background-color: #0f0f1a;
    color: #e8e8f0;
}
.hero-wrap {
    background: linear-gradient(135deg, rgba(34, 211, 238, 0.14) 0%, rgba(165, 152, 255, 0.13) 50%, rgba(26, 26, 46, 0.92) 100%);
    border: 1px solid rgba(158, 158, 184, 0.20);
    border-radius: 22px;
    padding: 2.0rem 2.2rem;
    margin-bottom: 1.25rem;
}
.hero-kicker {
    display: inline-block;
    background: rgba(34, 211, 238, 0.14);
    border: 1px solid rgba(34, 211, 238, 0.35);
    color: #22d3ee;
    padding: 0.28rem 0.78rem;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    letter-spacing: 0.03em;
    margin-bottom: 0.85rem;
}
.hero-name {
    font-size: 2.5rem;
    font-weight: 800;
    color: #e8e8f0;
    letter-spacing: -0.03em;
    line-height: 1.1;
    margin: 0 0 0.35rem 0;
}
.hero-role {
    font-size: 1.28rem;
    font-weight: 600;
    background: linear-gradient(90deg, #22d3ee 0%, #a598ff 60%, #ff4d7d 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.55rem;
}
.hero-sub {
    font-size: 0.98rem;
    color: #9e9eb8;
    max-width: 720px;
    line-height: 1.55;
    margin-bottom: 0.95rem;
}
.hero-meta {
    font-size: 0.85rem;
    color: #cbd5e1;
}
.hero-meta a {
    color: #22d3ee;
    text-decoration: none;
    font-weight: 600;
    margin-right: 1.05rem;
}
.hero-meta a:hover { text-decoration: underline; }
.kpi-card {
    background: #1a1a2e;
    border: 1px solid rgba(158, 158, 184, 0.14);
    border-radius: 16px;
    padding: 1.1rem 1.2rem;
    margin-bottom: 0.75rem;
    transition: transform 0.16s ease, border-color 0.16s ease;
}
.kpi-card:hover { border-color: rgba(34, 211, 238, 0.48); transform: translateY(-2px); }
.kpi-label { font-size: 0.73rem; text-transform: uppercase; letter-spacing: 0.06em; color: #9e9eb8; font-weight: 600; margin-bottom: 0.3rem; }
.kpi-value { font-size: 1.85rem; font-weight: 700; color: #e8e8f0; line-height: 1.12; margin-bottom: 0.45rem; }
.kpi-pill { display: inline-block; padding: 0.18rem 0.6rem; border-radius: 999px; font-size: 0.74rem; font-weight: 600; }
.pill-cyan { background: rgba(34, 211, 238, 0.16); color: #22d3ee; }
.pill-indigo { background: rgba(165, 152, 255, 0.20); color: #a598ff; }
.pill-green { background: rgba(16, 185, 129, 0.18); color: #34d399; }
.pill-pink { background: rgba(255, 77, 125, 0.18); color: #ff4d7d; }
.pill-amber { background: rgba(245, 158, 11, 0.20); color: #fbbf24; }
.surface-card {
    background: #1a1a2e;
    border: 1px solid rgba(158, 158, 184, 0.14);
    border-radius: 16px;
    padding: 1.2rem 1.35rem;
    margin-bottom: 0.9rem;
    height: 100%;
}
.surface-card.cyan { border-top: 3px solid #22d3ee; }
.surface-card.indigo { border-top: 3px solid #a598ff; }
.surface-card.pink { border-top: 3px solid #ff4d7d; }
.surface-card.green { border-top: 3px solid #34d399; }
.surface-card.amber { border-top: 3px solid #fbbf24; }
.exp-card {
    background: #1a1a2e;
    border: 1px solid rgba(158, 158, 184, 0.14);
    border-left: 3px solid #22d3ee;
    border-radius: 14px;
    padding: 1.15rem 1.35rem;
    margin-bottom: 0.9rem;
}
.exp-card.indigo { border-left-color: #a598ff; }
.exp-card.green { border-left-color: #34d399; }
.exp-card.amber { border-left-color: #fbbf24; }
.exp-card.pink { border-left-color: #ff4d7d; }
.exp-head { display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.2rem; }
.exp-role { font-size: 1.12rem; font-weight: 700; color: #e8e8f0; }
.exp-period { font-size: 0.82rem; color: #9e9eb8; font-weight: 600; }
.exp-company { font-size: 0.92rem; color: #22d3ee; font-weight: 600; margin-bottom: 0.55rem; }
.exp-list { margin: 0.2rem 0 0.7rem 1.1rem; padding: 0; color: #cbd5e1; font-size: 0.90rem; line-height: 1.5; }
.exp-list li { margin-bottom: 0.35rem; }
.exp-list b { color: #f8fafc; }
.chip-row { display: flex; flex-wrap: wrap; gap: 0.42rem; margin-top: 0.45rem; }
.skill-chip {
    background: rgba(158, 158, 184, 0.12);
    border: 1px solid rgba(158, 158, 184, 0.18);
    color: #e8e8f0;
    padding: 0.22rem 0.68rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 500;
}
.section-title { font-size: 1.12rem; font-weight: 700; color: #e8e8f0; margin: 1.1rem 0 0.55rem 0; }
.proj-title { font-size: 1.15rem; font-weight: 700; color: #e8e8f0; margin: 0.35rem 0 0.3rem 0; }
.proj-summary { font-size: 0.90rem; color: #cbd5e1; line-height: 1.5; margin-bottom: 0.45rem; }
.proj-impact { font-size: 0.82rem; color: #34d399; font-weight: 600; margin-bottom: 0.55rem; }
.stTabs [data-baseweb="tab-list"] {
    gap: 0.45rem;
    background: #1a1a2e;
    border: 1px solid rgba(158, 158, 184, 0.14);
    border-radius: 12px;
    padding: 0.32rem;
    margin-bottom: 1.15rem;
    flex-wrap: wrap;
}
.stTabs [data-baseweb="tab"] { border-radius: 9px; padding: 0.48rem 0.98rem; font-weight: 600; color: #9e9eb8 !important; border: none !important; }
.stTabs [aria-selected="true"] { background: rgba(34, 211, 238, 0.16) !important; color: #e8e8f0 !important; }
.stTabs [data-baseweb="tab-highlight"] { display: none; }

/* Dark contact form */
.contact-form input[type=text],
.contact-form input[type=email],
.contact-form textarea {
    width: 100%;
    padding: 12px 14px;
    background: #0f0f1a;
    color: #e8e8f0;
    border: 1px solid rgba(158, 158, 184, 0.28);
    border-radius: 10px;
    box-sizing: border-box;
    margin-top: 6px;
    margin-bottom: 14px;
    font-size: 0.92rem;
}
.contact-form input::placeholder,
.contact-form textarea::placeholder { color: #6e6e8f; }
.contact-form input:focus,
.contact-form textarea:focus {
    outline: none;
    border-color: #22d3ee;
}
.contact-form button[type=submit] {
    background: linear-gradient(90deg, #22d3ee 0%, #a598ff 100%);
    color: #0f0f1a;
    font-weight: 700;
    padding: 11px 26px;
    border: none;
    border-radius: 10px;
    cursor: pointer;
    font-size: 0.92rem;
}
.contact-form button[type=submit]:hover { opacity: 0.92; }
.footer-note { text-align: center; font-size: 0.80rem; color: #9e9eb8; margin-top: 2.2rem; }
</style>
"""


def inject_styles() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def kpi_card(label: str, value: str, pill: str, pill_cls: str = "pill-cyan") -> str:
    return (
        f'<div class="kpi-card">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>'
        f'<span class="kpi-pill {pill_cls}">{pill}</span>'
        f"</div>"
    )


def chip_row(items: list[str]) -> str:
    chips = "".join(f'<span class="skill-chip">{item}</span>' for item in items)
    return f'<div class="chip-row">{chips}</div>'
