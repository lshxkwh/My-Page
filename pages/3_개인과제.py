import streamlit as st

st.set_page_config(page_title="개인과제", page_icon="📝", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:ital,wght@0,300;0,400;1,300&display=swap');
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0d0d0d; color: #f0ede6;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background-color: #0a0a0a; border-right: 1px solid #1e1e1e; }
.block-container { padding: 3rem 4rem 4rem 4rem; max-width: 1100px; margin: auto; }
h1, h2, h3 { font-family: 'Syne', sans-serif; }
.page-label { font-size: 0.75rem; letter-spacing: 0.2em; text-transform: uppercase; color: #b5ff4d; margin-bottom: 1rem; }
.page-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2rem, 5vw, 3.5rem);
    font-weight: 800; line-height: 1.1;
    margin: 0 0 1rem 0; letter-spacing: -0.03em;
}
.page-title span { color: #b5ff4d; }
.page-desc { font-size: 1rem; color: #aaa; font-weight: 300; line-height: 1.7; max-width: 600px; margin-bottom: 3rem; }
.section-title {
    font-family: 'Syne', sans-serif; font-size: 0.7rem;
    letter-spacing: 0.25em; text-transform: uppercase;
    color: #555; margin-bottom: 1.5rem;
    display: flex; align-items: center; gap: 1rem;
}
.section-title::after { content: ''; flex: 1; height: 1px; background: #2a2a2a; }
.assignment-card {
    background: #111; border: 1px solid #222;
    border-radius: 4px; padding: 1.8rem; margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.assignment-card:hover { border-color: #b5ff4d33; }
.assignment-num { font-size: 0.7rem; color: #555; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 0.4rem; }
.assignment-title { font-family: 'Syne', sans-serif; font-size: 1.1rem; font-weight: 700; margin-bottom: 0.4rem; }
.assignment-desc { font-size: 0.9rem; color: #777; font-weight: 300; line-height: 1.6; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="padding: 3rem 0 2rem 0; border-bottom: 1px solid #2a2a2a; margin-bottom: 3rem;">
  <div class="page-label">✦ Individual Assignments</div>
  <div class="page-title">개인<span> 과제</span></div>
  <div class="page-desc">교육 과정 중 수행한 개인 과제 모음입니다. 각 과제별로 학습한 내용을 정리했습니다.</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">과제 목록</div>', unsafe_allow_html=True)

# ✏️ 여기에 개인과제를 추가하세요!
assignments = [
    {
        "num": "Assignment 01",
        "title": "과제 제목을 입력하세요",
        "desc": "과제 설명을 입력하세요.",
        "link": ""  # GitHub 링크나 파일 링크
    },
    {
        "num": "Assignment 02",
        "title": "과제 제목을 입력하세요",
        "desc": "과제 설명을 입력하세요.",
        "link": ""
    },
]

for a in assignments:
    st.markdown(f"""
    <div class="assignment-card">
      <div class="assignment-num">{a['num']}</div>
      <div class="assignment-title">{a['title']}</div>
      <div class="assignment-desc">{a['desc']}</div>
    </div>
    """, unsafe_allow_html=True)
    if a["link"]:
        st.link_button("🔗 보러가기", a["link"])
    st.markdown("<div style='margin-bottom:0.5rem'></div>", unsafe_allow_html=True)
