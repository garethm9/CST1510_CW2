
import streamlit as st

from app_model.db import connect_database
from app_model.users import get_profile_picture


def init_session():
    """Make sure the three login values exist."""

    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""


def log_in(username, role):
    """Log in a user."""

    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role

    st.write(
        f"{username}, you have successfully logged in. Welcome!"
    )


def log_out():
    """Log out the current user."""

    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""

    st.write(
        "You have successfully logged out of your account. See you soon!"
    )


def require_login():
    """Check login and display the user's profile in the sidebar."""

    init_session()

    if not st.session_state["logged_in"]:
        st.warning("Please log in first: go to the Home page.")
        st.stop()

    username = st.session_state["username"]

    conn = connect_database()

    try:
        picture = get_profile_picture(conn, username)

        with st.sidebar:

            # Display profile picture
            if picture:
                st.image(picture, width=110)
            else:
                st.write("👤")

            # Display username
            st.markdown(f"### {username}")

            st.caption("Logged in")

            st.divider()

    finally:
        conn.close()
