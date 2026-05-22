import streamlit as st

st.set_page_config(page_title="이성훈 포트폴리오", page_icon="✦", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:ital,wght@0,300;0,400;1,300&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0d0d0d;
    color: #f0ede6;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: transparent; }
.block-container { padding: 3rem 4rem 4rem 4rem; max-width: 1100px; margin: auto; }
h1, h2, h3 { font-family: 'Syne', sans-serif; }

/* 사이드바 스타일 */
[data-testid="stSidebar"] {
    background-color: #0a0a0a;
    border-right: 1px solid #1e1e1e;
}
[data-testid="stSidebar"] * { font-family: 'DM Sans', sans-serif; color: #888; }
[data-testid="stSidebarNavLink"] { border-radius: 2px; }

.hero {
    padding: 5rem 0 3rem 0;
    border-bottom: 1px solid #2a2a2a;
    margin-bottom: 4rem;
}
.hero-label {
    font-size: 0.75rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #b5ff4d;
    margin-bottom: 1.2rem;
}
.hero-name {
    font-family: 'Syne', sans-serif;
    font-size: clamp(3rem, 7vw, 6rem);
    font-weight: 800;
    line-height: 1.0;
    margin: 0 0 1.5rem 0;
    letter-spacing: -0.03em;
}
.hero-name span { color: #b5ff4d; }
.hero-bio {
    font-size: 1.1rem;
    font-weight: 300;
    color: #aaa;
    max-width: 520px;
    line-height: 1.7;
}
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #555;
    margin-bottom: 2rem;
    display: flex;
    align-items: center;
    gap: 1rem;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: #2a2a2a;
}
.skill-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 0.6rem;
    margin-bottom: 3.5rem;
}
.skill-tag {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    color: #ccc;
    padding: 0.4rem 0.9rem;
    border-radius: 2px;
    font-size: 0.85rem;
    font-weight: 300;
}
</style>
""", unsafe_allow_html=True)

# ✦ 히어로
st.markdown("""
<div class="hero">
  <div class="hero-label">✦ Portfolio</div>
  <div class="hero-name">이 성 훈<span>.</span></div>
  <div class="hero-bio">
    데이터를 분석하고, 문제를 해결하는 과정을 교육 수강 중입니다.
  </div>
</div>
""", unsafe_allow_html=True)

# ✦ 기술 스택
st.markdown('<div class="section-title">기술 스택</div>', unsafe_allow_html=True)
skills = ["Python", "Streamlit", "Tableau", "ADsP", "Pandas", "NumPy", "scikit-learn", "Git"]
tags_html = '<div class="skill-grid">' + "".join(f'<span class="skill-tag">{s}</span>' for s in skills) + '</div>'
st.markdown(tags_html, unsafe_allow_html=True)

# ✦ 연락처
st.markdown('<div class="section-title" style="margin-top:1rem;">연락처</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
with col1:
    st.link_button("📧 이메일", "mailto:lshxkwh@gmail.com")
with col2:
    st.link_button("🐙 GitHub", "https://github.com/lshxkwh")
with col3:
    st.link_button("📸 Instagram", "https://www.instagram.com/huni_0131/")
