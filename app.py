import streamlit as st
from knowledge_base import INTERESTS, SKILLS
from engine import recommend
from nlp import analyse

st.set_page_config(page_title="Project Advisor", page_icon="🎓")
st.markdown("""<style>
.stApp{background:linear-gradient(160deg,#EEF2FF,#FDF2F8 50%,#ECFEFF);color:#1E1B4B;color-scheme:light}
.stApp p,.stApp li,.stApp h2,.stApp h3,.stApp summary span{color:#1E1B4B}
header[data-testid="stHeader"]{background:transparent}
.hero{background:linear-gradient(120deg,#4F46E5,#9333EA 55%,#DB2777);border-radius:18px;padding:26px}
.stApp .hero h1,.stApp .hero p{color:#fff;margin:0}
div[data-testid="stForm"]{background:#fff;border:2px solid #C7D2FE;border-radius:16px}
div[data-baseweb="select"]>div{background:#EEF2FF;color:#1E1B4B}
div[data-testid="stExpander"] details{background:#fff;border:2px solid #FBCFE8}
div[data-testid="stFormSubmitButton"] button{background:#7C3AED;border:0;width:100%}
.stApp div[data-testid="stFormSubmitButton"] button p{color:#fff}
</style><div class="hero"><h1>🎓 Project Advisor</h1><p>Find a final year project that suits you.</p></div>""",
            unsafe_allow_html=True)

with st.form("facts"):
    about = st.text_area("Describe yourself and your idea (optional)",
                         placeholder="I know Python but not hardware. I like farming and have 5 months.")
    interests = st.multiselect("What are you interested in?", INTERESTS)
    skills = st.multiselect("What can you already use?", SKILLS)
    months = st.slider("How many months do you have?", 2, 8, 4)
    level = st.radio("How challenging should it be?", ["Easy", "Medium", "Hard"], index=1, horizontal=True)
    go = st.form_submit_button("Suggest projects")

if go:
    nlp = analyse(about)
    if not (interests or skills or nlp["words"]):
        st.warning("Choose an interest or skill, or describe yourself in more detail.")
    else:
        # What you write about time and difficulty overrides the controls
        chosen = nlp["level"] or ["Easy", "Medium", "Hard"].index(level) + 1
        results, fired = recommend(interests, skills, nlp["months"] or months, chosen, nlp["words"])
        if nlp["words"] or nlp["ignored"]:
            st.caption(f"Understood: {', '.join(sorted(nlp['words'])) or 'nothing'}. "
                       f"Left out: {', '.join(sorted(nlp['ignored'])) or 'nothing'}.")
        if not results:
            st.info("No match. Add another interest or skill, or allow more months.")
        for n, r in enumerate(results):
            with st.expander(f"{r['name']}: {r['score']}% match", expanded=n == 0):
                st.markdown("**Why this project**\n\n" + "\n".join(f"- {w}" for w in r["why"]))
                if r["learn"]:
                    st.markdown("**Skills to learn:** " + ", ".join(r["learn"]))
                st.markdown("**First steps:** " + r["steps"])
        if fired:
            with st.expander(f"Rules used ({len(fired)})"):
                st.code("\n".join(fired), language=None)
