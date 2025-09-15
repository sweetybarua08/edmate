import streamlit as st
from utils import load_users
from matching import find_matches

# Streamlit page config
st.set_page_config(page_title="Ed-Mate MVP", page_icon=":books:", layout="centered")

# Load users
users = load_users()

st.title("Ed-Mate: Find Your Learning Partner")

# Sidebar: select current user
user_names = [u["name"] for u in users]
current_user_name = st.sidebar.selectbox("Select your profile", user_names)
current_user = next(u for u in users if u["name"] == current_user_name)

# Find matches button
if st.button("Find Matches"):
    matches = find_matches(current_user, users)
    if matches:
        st.subheader(f"Matches for {current_user_name}:")
        for match in matches:
            u = match["user"]
            st.markdown(f"**{u['name']}** | Score: {match['score']}")
            st.markdown(f"- Skills: Have {', '.join(u['skills_have'])} | Wants {', '.join(u['skills_want'])}")
            st.markdown(f"- Goals: {u['goals'][0]} | Availability: {u['availability']} | Style: {u['style']}")
            st.markdown("---")
    else:
        st.write("No matches found yet.")
