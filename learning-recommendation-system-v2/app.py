import streamlit as st
from auth import create_tables, register, login
from model.recommender import recommend, skill_gap_recommend
from history import save_history, get_history, completion_percentage
from admin import admin_stats
from certificate import generate_certificate

create_tables()
st.set_page_config("Learning Recommender V8")

if "user" not in st.session_state:
    st.session_state.user = None

st.title("🎓 Personalized Learning Recommendation System (V8)")

menu = st.sidebar.selectbox("Menu", ["Login", "Sign Up"])

if menu == "Sign Up":
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")
    if st.button("Register"):
        st.success("Account created!") if register(u, p) else st.error("User exists")

if menu == "Login":
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")
    if st.button("Login"):
        if login(u, p):
            st.session_state.user = u
            st.success("Logged in")
        else:
            st.error("Invalid login")

if st.session_state.user:
    st.subheader(f"Welcome {st.session_state.user}")

    interests = st.multiselect("Interests", ["python","data","ai","ml","sql","cloud"])
    current = st.selectbox("Current Level", ["Beginner","Intermediate","Advanced"])
    target = st.selectbox("Target Level", ["Beginner","Intermediate","Advanced"])

    if st.button("Generate Learning Path"):
        res = recommend(interests, current, target).head(5)
        for r in res.itertuples():
            st.write(r.title, "⭐", r.rating)
            if st.button(f"✔ Complete {r.title}"):
                save_history(st.session_state.user, r.title)

    st.subheader("📈 Progress")
    progress = completion_percentage(st.session_state.user)
    st.progress(progress)

    if progress == 100:
        if st.button("🎓 Download Certificate"):
            file = generate_certificate(st.session_state.user)
            st.success(f"Certificate saved as {file}")

    if st.session_state.user == "admin":
        st.subheader("📊 Admin Dashboard")
        users, popular = admin_stats()
        st.write("Total Users:", users)
        for p in popular[:5]:
            st.write("🔥", p[0], p[1])

    if st.button("Logout"):
        st.session_state.user = None
