from pathlib import Path

from PIL import Image
import streamlit as st

from config import (
    CERTIFICATIONS,
    EDUCATION,
    EXPERIENCE,
    IMPACT_METRICS,
    PILLARS,
    PROFILE,
    PROJECTS,
    SKILL_GROUPS,
)
from styles import chip_row, inject_styles, kpi_card

st.set_page_config(
    page_title=f"{PROFILE['name']} — {PROFILE['headline']}",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)
inject_styles()

BASE_DIR = Path(__file__).parent

# ---------------- Hero Banner ----------------
st.markdown(
    f"""
    <div class="hero-wrap">
        <div class="hero-kicker">● {PROFILE['availability']}</div>
        <div class="hero-name">{PROFILE['name']}</div>
        <div class="hero-role">{PROFILE['headline']}</div>
        <div class="hero-sub">{PROFILE['subheadline']}</div>
        <div class="hero-meta">
            <span>📍 {PROFILE['location']}</span> &nbsp;&nbsp;·&nbsp;&nbsp;
            <a href="mailto:{PROFILE['email']}">Email</a>
            <a href="{PROFILE['github_url']}" target="_blank">GitHub</a>
            <a href="{PROFILE['linkedin_url']}" target="_blank">LinkedIn</a>
            <a href="{PROFILE['twitter_url']}" target="_blank">X / Twitter</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Direct Resume Download Button
resume_file = BASE_DIR / PROFILE["resume_path"]
dl_col, _ = st.columns([1.2, 3.8])
with dl_col:
    if resume_file.exists():
        st.download_button(
            label="📄 Download Resume (PDF)",
            data=resume_file.read_bytes(),
            file_name="Akebu_Simasiku_Resume.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

# ---------------- Navigation Tabs ----------------
tab_ov, tab_exp, tab_proj, tab_skills, tab_contact = st.tabs(
    ["✨ Overview", "💼 Experience", "🚀 Projects", "🛠️ Tech Stack", "📬 Contact"]
)

# ---------------- TAB 1: OVERVIEW ----------------
with tab_ov:
    cols = st.columns(4)
    for col, (lbl, val, pill, cls) in zip(cols, IMPACT_METRICS):
        col.markdown(kpi_card(lbl, val, pill, cls), unsafe_allow_html=True)

    st.markdown('<div class="section-title">What I Do</div>', unsafe_allow_html=True)
    pcols = st.columns(3)
    for col, p in zip(pcols, PILLARS):
        col.markdown(
            f'<div class="surface-card {p["accent"]}">'
            f'<div class="proj-title">{p["title"]}</div>'
            f'<div class="proj-summary">{p["desc"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

    ed_col, cert_col = st.columns([1.15, 1.0])
    with ed_col:
        st.markdown('<div class="section-title">Education</div>', unsafe_allow_html=True)
        for ed in EDUCATION:
            st.markdown(
                f'<div class="exp-card indigo">'
                f'<div class="exp-head"><span class="exp-role">{ed["degree"]}</span>'
                f'<span class="exp-period">{ed["period"]}</span></div>'
                f'<div class="exp-company">{ed["school"]}</div>'
                f'<div class="proj-summary">{ed["note"]}</div>'
                f"</div>",
                unsafe_allow_html=True,
            )

    with cert_col:
        st.markdown('<div class="section-title">Certifications</div>', unsafe_allow_html=True)
        for name, issuer, pill_cls in CERTIFICATIONS:
            st.markdown(
                f'<div class="kpi-card" style="padding:0.85rem 1.05rem;">'
                f'<div class="exp-role" style="font-size:0.96rem;margin-bottom:0.35rem;">{name}</div>'
                f'<span class="kpi-pill {pill_cls}">{issuer}</span>'
                f"</div>",
                unsafe_allow_html=True,
            )

# ---------------- TAB 2: EXPERIENCE ----------------
with tab_exp:
    st.markdown('<div class="section-title">Work Experience (4 Years)</div>', unsafe_allow_html=True)
    for item in EXPERIENCE:
        bullets = "".join(f"<li>{b}</li>" for b in item["highlights"])
        st.markdown(
            f'<div class="exp-card {item["accent"]}">'
            f'<div class="exp-head">'
            f'<span class="exp-role">{item["role"]}</span>'
            f'<span class="exp-period">{item["period"]}</span>'
            f"</div>"
            f'<div class="exp-company">{item["company"]} · {item["location"]}</div>'
            f'<ul class="exp-list">{bullets}</ul>'
            f'{chip_row(item["tags"])}'
            f"</div>",
            unsafe_allow_html=True,
        )

# ---------------- TAB 3: PROJECTS ----------------
with tab_proj:
    st.markdown('<div class="section-title">Selected Projects & Case Studies</div>', unsafe_allow_html=True)
    for proj in PROJECTS:
        with st.container():
            img_path = BASE_DIR / proj["image"] if proj.get("image") else None
            if img_path and img_path.exists():
                c_img, c_txt = st.columns([1.0, 2.1])
                with c_img:
                    st.image(Image.open(img_path), use_container_width=True)
                with c_txt:
                    link_html = (
                        f'<div style="margin-top:0.55rem;"><a href="{proj["link_url"]}" target="_blank" '
                        f'style="color:#22d3ee;font-weight:600;text-decoration:none;">{proj["link_label"]} →</a></div>'
                        if proj.get("link_url")
                        else ""
                    )
                    st.markdown(
                        f'<div class="surface-card cyan">'
                        f'<span class="kpi-pill pill-indigo">{proj["category"]}</span>'
                        f'<div class="proj-title">{proj["title"]}</div>'
                        f'<div class="proj-summary">{proj["summary"]}</div>'
                        f'<div class="proj-impact">✦ {proj["impact"]}</div>'
                        f'{chip_row(proj["stack"])}'
                        f"{link_html}"
                        f"</div>",
                        unsafe_allow_html=True,
                    )
            else:
                link_html = (
                    f'<div style="margin-top:0.55rem;"><a href="{proj["link_url"]}" target="_blank" '
                    f'style="color:#22d3ee;font-weight:600;text-decoration:none;">{proj["link_label"]} →</a></div>'
                    if proj.get("link_url")
                    else ""
                )
                st.markdown(
                    f'<div class="surface-card indigo">'
                    f'<span class="kpi-pill pill-cyan">{proj["category"]}</span>'
                    f'<div class="proj-title">{proj["title"]}</div>'
                    f'<div class="proj-summary">{proj["summary"]}</div>'
                    f'<div class="proj-impact">✦ {proj["impact"]}</div>'
                    f'{chip_row(proj["stack"])}'
                    f"{link_html}"
                    f"</div>",
                    unsafe_allow_html=True,
                )

# ---------------- TAB 4: TECH STACK ----------------
with tab_skills:
    st.markdown('<div class="section-title">Technical Toolkit</div>', unsafe_allow_html=True)
    items = list(SKILL_GROUPS.items())
    accents = ["cyan", "indigo", "green", "pink", "amber", "cyan"]
    for i in range(0, len(items), 2):
        c1, c2 = st.columns(2)
        for col, offset in ((c1, 0), (c2, 1)):
            if i + offset < len(items):
                group, skills = items[i + offset]
                col.markdown(
                    f'<div class="surface-card {accents[(i + offset) % len(accents)]}">'
                    f'<div class="proj-title">{group}</div>'
                    f'{chip_row(skills)}'
                    f"</div>",
                    unsafe_allow_html=True,
                )

# ---------------- TAB 5: CONTACT ----------------
with tab_contact:
    st.markdown('<div class="section-title">Let’s Build Something Reliable</div>', unsafe_allow_html=True)
    left, right = st.columns([1.35, 1.0])
    with left:
        st.markdown(
            f"""
            <div class="surface-card cyan">
                <div class="proj-summary">Hiring for a remote <b>Data Engineer</b>, <b>Analytics Engineer</b>, or <b>Power BI Developer</b> — or want to collaborate on a project? Send a message below.</div>
                <form class="contact-form" action="https://formsubmit.co/{PROFILE['email']}" method="POST">
                    <input type="hidden" name="_captcha" value="false">
                    <input type="hidden" name="_subject" value="New message from Akebu's Portfolio">
                    <input type="text" name="name" placeholder="Your name" required>
                    <input type="email" name="email" placeholder="Your email" required>
                    <textarea name="message" rows="4" placeholder="Tell me about the role or project..." required></textarea>
                    <button type="submit">Send Message</button>
                </form>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Email</div>
                <div class="exp-role" style="font-size:1.0rem;margin-bottom:0.35rem;">{PROFILE['email']}</div>
                <a href="mailto:{PROFILE['email']}" style="color:#22d3ee;text-decoration:none;font-size:0.86rem;font-weight:600;">Open email app →</a>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">GitHub</div>
                <div class="exp-role" style="font-size:1.0rem;margin-bottom:0.35rem;">github.com/akebu6</div>
                <a href="{PROFILE['github_url']}" target="_blank" style="color:#22d3ee;text-decoration:none;font-size:0.86rem;font-weight:600;">View repositories →</a>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Location & Work Mode</div>
                <div class="exp-role" style="font-size:1.0rem;margin-bottom:0.35rem;">Lusaka, Zambia (CAT / UTC+2)</div>
                <span class="kpi-pill pill-green">Remote · US / EU / Global</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown(
    f'<div class="footer-note">Built with Streamlit · {PROFILE["name"]} © 2026</div>',
    unsafe_allow_html=True,
)
