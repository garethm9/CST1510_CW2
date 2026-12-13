
import streamlit as st

from app_model.db import connect_database
from app_model.session import require_login
from app_model.users import (
    get_profile_picture,
    save_profile_picture
)

st.set_page_config(
    page_title="My Profile",
    page_icon="👤",
    layout="wide"
)

# Check that user is logged in
require_login()

username = st.session_state["username"]

st.title("👤 My Profile")

st.write(f"Welcome, {username}!")
st.write("Manage your personal profile picture here.")

st.divider()

conn = connect_database()

try:
    # Display current profile picture
    st.subheader("Your Profile Picture")

    current_picture = get_profile_picture(conn, username)

    if current_picture:
        st.image(
            current_picture,
            width=200,
            caption="Current profile picture"
        )
    else:
        st.info("You have not uploaded a profile picture yet.")

    st.divider()

    # Upload new picture
    st.subheader("Upload or Change Picture")

    uploaded_file = st.file_uploader(
        "Choose a profile picture",
        type=["jpg", "jpeg", "png"],
        help="Maximum image size: 5 MB."
    )

    if uploaded_file is not None:

        st.write("Picture preview:")

        st.image(
            uploaded_file,
            width=200
        )

        if st.button("Save Profile Picture", type="primary"):

            success, message = save_profile_picture(
                conn,
                username,
                uploaded_file
            )

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)

finally:
    conn.close()
