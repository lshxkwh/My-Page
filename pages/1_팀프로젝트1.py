import streamlit as st

st.set_page_config(page_title="1팀 프로젝트", page_icon="📊", layout="wide")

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
.page-label {
    font-size: 0.75rem; letter-spacing: 0.2em;
    text-transform: uppercase; color: #b5ff4d; margin-bottom: 1rem;
}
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
.info-card {
    background: #111; border: 1px solid #222;
    border-radius: 4px; padding: 1.5rem; margin-bottom: 1rem;
}
.info-label { font-size: 0.7rem; letter-spacing: 0.15em; text-transform: uppercase; color: #555; margin-bottom: 0.4rem; }
.info-value { font-size: 1rem; color: #ddd; font-weight: 300; }
.tech-tag {
    display: inline-block; background: #1a1a1a;
    border: 1px solid #2a2a2a; color: #ccc;
    padding: 0.3rem 0.8rem; border-radius: 2px;
    font-size: 0.8rem; margin: 0.2rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="padding: 3rem 0 2rem 0; border-bottom: 1px solid #2a2a2a; margin-bottom: 3rem;">
  <div class="page-label">✦ Team Project 01</div>
  <div class="page-title">흡연과 신체변화의<br><span>상관성 분석</span></div>
  <div class="page-desc">데이터로 증명하는 흡연과 신체변화의 상관성. 실제 데이터를 기반으로 흡연 여부와 다양한 신체 지표 간의 관계를 분석한 팀 프로젝트입니다.</div>
</div>
""", unsafe_allow_html=True)

# 프로젝트 정보
st.markdown('<div class="section-title">프로젝트 정보</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="info-card">
      <div class="info-label">유형</div>
      <div class="info-value">팀 프로젝트 (1회차)</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="info-card">
      <div class="info-label">주제</div>
      <div class="info-value">흡연 & 신체변화 상관관계</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="info-card">
      <div class="info-label">사용 기술</div>
      <div class="info-value">Python · Streamlit · Matplotlib · NumPy</div>
    </div>""", unsafe_allow_html=True)

# 기술 스택
st.markdown('<div class="section-title" style="margin-top:2rem;">사용 기술</div>', unsafe_allow_html=True)
techs = ["Python", "Streamlit", "Matplotlib", "NumPy", "Pandas"]
st.markdown("".join(f'<span class="tech-tag">{t}</span>' for t in techs), unsafe_allow_html=True)

# 포트폴리오 링크
st.markdown('<div class="section-title" style="margin-top:2.5rem;">포트폴리오</div>', unsafe_allow_html=True)
st.link_button("📄 Canva 포트폴리오 보러가기 →", "https://www.canva.com/design/DAHGnT-xIbo/BwzJJEfZKKHRhUZ4tTxwOQ/edit?ui=eyJEIjp7IlAiOnsiQiI6ZmFsc2V9fX0")
