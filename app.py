
import streamlit as st
from pathlib import Path

# =========================
# Page configuration
# =========================
st.set_page_config(
    page_title="Seoha Lee",
    page_icon="📄",
    layout="wide"
)

# =========================
# Minimal academic website CSS
# Inspired by simple Google Sites academic pages
# =========================
st.markdown("""
<style>
    .main {
        background-color: #ffffff;
    }

    .block-container {
        max-width: 980px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    h1 {
        font-size: 34px !important;
        font-weight: 500 !important;
        margin-bottom: 0.2rem !important;
    }

    h2 {
        font-size: 22px !important;
        font-weight: 500 !important;
        margin-top: 1.8rem !important;
        border-bottom: 1px solid #ddd;
        padding-bottom: 0.35rem;
    }

    h3 {
        font-size: 18px !important;
        font-weight: 500 !important;
        margin-top: 1.2rem !important;
    }

    p, li, div {
        font-size: 16px;
        line-height: 1.65;
    }

    .top-nav {
        border-bottom: 1px solid #ddd;
        padding-bottom: 0.7rem;
        margin-bottom: 2rem;
        color: #333333;
    }

    .top-nav a {
        margin-right: 24px;
        color: #333333;
        text-decoration: none;
        font-size: 15px;
    }

    .top-nav a:hover {
        text-decoration: underline;
    }

    .name-header {
        font-size: 30px;
        font-weight: 500;
        margin-bottom: 1.5rem;
    }

    .contact-box {
        line-height: 1.75;
        font-size: 16px;
    }

    .small-muted {
        color: #666;
        font-size: 14px;
    }

    .paper-title {
        font-weight: 600;
    }

    .footer {
        border-top: 1px solid #ddd;
        margin-top: 3rem;
        padding-top: 1rem;
        color: #777;
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# Data
# =========================
NAME = "Seoha Lee"
TITLE = "Ph.D. Student in Finance"
AFFILIATION = "Seoul National University"
LOCATION = "Seoul, Republic of Korea"
EMAIL = "seoha2@snu.ac.kr"

EDUCATION = [
    ("Seoul National University", "Ph.D. in Finance", "2026–Present"),
    ("Yonsei University", "M.S. in Finance", "2026"),
    ("Yonsei University", "B.A. in Business Administration and Political Science & International Studies", "2023"),
]

EXPERIENCE = [
    ("Intern, Responsible Investment Team", "Korea Institute of Corporate Governance and Sustainability", "Jan 2025 – Apr 2025"),
    ("Research Assistant", "Korea Financial Telecommunications and Clearings Institute", "Apr 2024 – Jul 2024"),
    ("Intern", "The Institute of Korean Studies", "Mar 2020 – Jul 2020"),
]

RESEARCH_INTERESTS = [
    "Corporate Finance",
    "Corporate Governance",
    "FinTech",
    "Banking",
]

PUBLICATIONS = [
    {
        "authors": "Lee, Seoha",
        "year": "2026",
        "title": "The Effects of Ex-Dividend Record Dates on Dividend Policy and Stock Price Volatility",
        "venue": "Master’s Thesis, Yonsei University",
    },
    {
        "authors": "Lee, Seoha with Jang, Inkee",
        "year": "2024",
        "title": "CBDC Policy Direction and Strategies: Focusing on the Financial and Institutional Sectors",
        "venue": "Journal of CEO and Management Studies, 27(3), 279–300",
    },
]

PROJECTS = [
    {
        "authors": "Lee, Seoha with Jang, Inkee",
        "year": "2024",
        "title": "The Direction of CBDC Adoption in Korea and Its Impact on the Financial Industry",
        "venue": "Research project conducted with Korea Financial Telecommunications and Clearings Institute",
    }
]

TECHNICAL_SKILLS = ["Python", "Stata", "R", "Tableau", "Excel", "PowerPoint"]
LANGUAGES = ["Korean (Native)", "English (Fluent)", "Chinese (Intermediate)"]

# Optional local files
CV_FILE = Path("CV_Seoha Lee.pdf")
PHOTO_FILE = Path("profile.jpg")

# =========================
# Header / navigation
# =========================
st.markdown(f"<div class='name-header'>{NAME}</div>", unsafe_allow_html=True)

st.markdown("""
<div class="top-nav">
    <a href="#home">Home</a>
    <a href="#cv">CV</a>
    <a href="#research">Research</a>
    <a href="#korean-cv">한글이력서</a>
</div>
""", unsafe_allow_html=True)

# =========================
# Home
# =========================
st.markdown("<a id='home'></a>", unsafe_allow_html=True)

left, right = st.columns([1, 2.2], gap="large")

with left:
    if PHOTO_FILE.exists():
        st.image(str(PHOTO_FILE), width=230)
    else:
        st.markdown("""
        <div style="
            width:230px;
            height:280px;
            border:1px solid #ddd;
            display:flex;
            align-items:center;
            justify-content:center;
            color:#888;
            font-size:14px;
            margin-bottom:1rem;
        ">
            profile.jpg
        </div>
        """, unsafe_allow_html=True)

with right:
    st.markdown(f"""
    <div class="contact-box">
        <b>{NAME}</b><br><br>
        {TITLE}<br>
        {AFFILIATION}<br>
        {LOCATION}<br><br>
        E-Mail: <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown("## Research Interests")
st.write(", ".join(RESEARCH_INTERESTS))

# =========================
# CV
# =========================
st.markdown("<a id='cv'></a>", unsafe_allow_html=True)
st.markdown("## CV")

if CV_FILE.exists():
    with open(CV_FILE, "rb") as f:
        st.download_button(
            label="Download CV",
            data=f,
            file_name="CV_Seoha_Lee.pdf",
            mime="application/pdf"
        )
else:
    st.info("Place your CV file in the same folder as app.py and name it: CV_Seoha Lee.pdf")

st.markdown("### Education")
for school, degree, year in EDUCATION:
    st.markdown(f"- **{school}** — {degree}, {year}")

st.markdown("### Experience")
for role, institution, period in EXPERIENCE:
    st.markdown(f"- **{role}**, {institution} ({period})")

st.markdown("### Technical Skills")
st.write(", ".join(TECHNICAL_SKILLS))

st.markdown("### Language")
st.write(", ".join(LANGUAGES))

# =========================
# Research
# =========================
st.markdown("<a id='research'></a>", unsafe_allow_html=True)
st.markdown("## Research")

st.markdown("### Publication")
for item in PUBLICATIONS:
    st.markdown(
        f"- {item['authors']} ({item['year']}). "
        f"<span class='paper-title'>{item['title']}</span>. "
        f"{item['venue']}.",
        unsafe_allow_html=True
    )

st.markdown("### Project")
for item in PROJECTS:
    st.markdown(
        f"- {item['authors']} ({item['year']}). "
        f"<span class='paper-title'>{item['title']}</span>. "
        f"{item['venue']}.",
        unsafe_allow_html=True
    )

# =========================
# Korean CV
# =========================
st.markdown("<a id='korean-cv'></a>", unsafe_allow_html=True)
st.markdown("## 한글이력서")

st.markdown("""
**이서하**  
서울대학교 경영대학 재무금융 박사과정  

**연구 관심 분야**  
기업재무, 기업지배구조, 핀테크, 은행  

**주요 연구**  
- 후배당기준일이 배당정책 및 주가 변동성에 미치는 효과  
- CBDC 정책 방향성과 금융권 대응 전략  
""")

# =========================
# Footer
# =========================
st.markdown(f"""
<div class="footer">
    © 2026 {NAME}. This website is built with Streamlit.
</div>
""", unsafe_allow_html=True)
