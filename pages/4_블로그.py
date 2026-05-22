import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="블로그", page_icon="✍️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:ital,wght@0,300;0,400;1,300&display=swap');
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0d0d0d; color: #f0ede6;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background-color: #0a0a0a; border-right: 1px solid #1e1e1e; }
.block-container { padding: 2rem 4rem 2rem 4rem; max-width: 1200px; margin: auto; }
.page-label { font-size: 0.75rem; letter-spacing: 0.2em; text-transform: uppercase; color: #b5ff4d; margin-bottom: 0.5rem; }
.page-title {
    font-family: 'Syne', sans-serif;
    font-size: 2rem; font-weight: 800;
    margin: 0 0 0.5rem 0; letter-spacing: -0.03em;
}
.page-title span { color: #b5ff4d; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="padding: 1.5rem 0 1.5rem 0; border-bottom: 1px solid #2a2a2a; margin-bottom: 1.5rem;">
  <div class="page-label">✦ Blog</div>
  <div class="page-title">이성훈의 <span>블로그</span></div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([6, 1])
with col2:
    st.link_button("새 탭으로 열기 ↗", "https://lshxkwh.tistory.com/")

# 티스토리 블로그 iframe 임베드
components.html(
    """
    <iframe
        src="https://lshxkwh.tistory.com/"
        width="100%"
        height="850"
        style="border: 1px solid #2a2a2a; border-radius: 4px; background: #fff;"
        frameborder="0"
        scrolling="yes"
    ></iframe>
    """,
    height=870,
    scrolling=False,
)
