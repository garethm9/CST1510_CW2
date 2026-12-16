
import sqlite3
import bcrypt
import os
import re

from pathlib import Path
from io import BytesIO
from PIL import Image, ImageOps


#Profile pictures

PROFILE_FOLDER = Path(__file__).resolve().parent.parent / "profile_pictures"
PROFILE_FOLDER.mkdir(parents=True, exist_ok=True)


def save_profile_picture(conn, username, uploaded_file):
    """Save a user's uploaded profile picture."""

    if uploaded_file is None:
        return False, "Please select an image."

    try:
        image_data = uploaded_file.getvalue()

        # Maximum upload size: 5 MB
        if len(image_data) > 5 * 1024 * 1024:
            return False, "Image must be smaller than 5 MB."

        # Validate image
        image = Image.open(BytesIO(image_data))
        image.verify()

        # Reopen image for processing
        image = Image.open(BytesIO(image_data))
        image = ImageOps.exif_transpose(image)

        if image.width > 4096 or image.height > 4096:
            return False, "Image dimensions are too large."

        image = image.convert("RGB")
        image.thumbnail((500, 500))

        # Find user
        user = get_user(conn, username)

        if user is None:
            return False, "User not found."

        user_id = user[0]

        # Save image using the user's ID
        picture_path = PROFILE_FOLDER / f"user_{user_id}.jpg"

        image.save(picture_path, format="JPEG", quality=90)

        # Store picture path in database
        cur = conn.cursor()

        cur.execute(
            """
            UPDATE users
            SET profile_picture = ?
            WHERE id = ?
            """,
            (str(picture_path), user_id)
        )

        conn.commit()
        cur.close()

        return True, "Profile picture updated successfully!"

    except (OSError, Image.DecompressionBombError):
        conn.rollback()
        return False, "Invalid or unsupported image file."

    except Exception as e:
        conn.rollback()
        return False, f"Could not save profile picture: {e}"


def get_profile_picture(conn, username):
    """Get the saved profile picture of a user."""

    user = get_user(conn, username)

    if user is None:
        return None

    # profile_picture is the fifth column (index 4)
    picture_path = user[4]

    if picture_path and os.path.isfile(picture_path):
        return picture_path

    return None


def update_profile_picture(conn, username, picture_path):
    """Update the stored profile picture path."""

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE users
        SET profile_picture = ?
        WHERE username = ?
        """,
        (picture_path, username)
    )

    conn.commit()
    cur.close()


# ---- Passwords -------------------------------------------------------------

def generate_hash(password):
    """Turn a password into a bcrypt hash."""

    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)

    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """Check whether the password matches the stored hash."""

    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


# ---- SQL: Create, Read, Update, Delete -------------------------------------

def add_user(conn, username, password_hash, role="user"):
    """Insert a new user without automatically generating an avatar."""

    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO users (username, password_hash, role)
            VALUES (?, ?, ?)
            """,
            (username, password_hash, role)
        )

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()


def get_user(conn, username):
    """Retrieve one user."""

    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    return cur.fetchone()


def get_all_users(conn):
    """Retrieve all users."""

    cur = conn.cursor()

    cur.execute("SELECT * FROM users")

    return cur.fetchall()


def update_role(conn, username, new_role):
    """Update a user's role."""

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE users
        SET role = ?
        WHERE username = ?
        """,
        (new_role, username)
    )

    conn.commit()
    cur.close()


def delete_user(conn, username):
    """Delete a user."""

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )

    conn.commit()
    cur.close()


# Register and Login

def register_user(conn, username, password):
    """Register a new user with password validation."""

    username = username.strip()

    if username == "":
        return False, "Username cannot be empty."

    valid, message = validate_password(password)

    if not valid:
        return False, message

    try:
        add_user(
            conn,
            username,
            generate_hash(password)
        )

    except sqlite3.IntegrityError:
        return False, "That username is already taken."

    except sqlite3.Error as e:
        return False, f"Database error: {e}"

    return True, "Registered. You can log in now."


def login_user(conn, username, password):
    """Check username and password during login."""

    username = username.strip()

    if username == "" or password == "":
        return False, "Please enter your username and password."

    try:
        # Find the user in the database
        user = get_user(conn, username)

        if user is None:
            return False, "Username not found."

        # Password hash is stored in column index 2
        stored_hash = user[2]

        # Verify the entered password using bcrypt
        if not is_valid_hash(password, stored_hash):
            return False, "Incorrect password. Please try again."

        return True, "Login successful."

    except (ValueError, TypeError):
        return False, "Unable to verify password. Please contact support."

    except sqlite3.Error as e:
        return False, f"Database error: {e}"


# ---- Migration -------------------------------------------------------------

def migrate_users_file(conn, path):
    """Copy users from the Week 9 users.txt into the database."""

    path = Path(path)

    if not path.exists():
        return 0

    added = 0

    with open(path, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            if not line or "," not in line:
                continue

            name, password_hash = line.split(",", 1)

            if get_user(conn, name) is None:

                add_user(conn, name, password_hash)
                added += 1

    return added


def validate_password(password):
    """Validate password using regex categories."""

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."

    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."

    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one number."

    if not re.search(r"[^A-Za-z0-9]", password):
        return False, "Password must contain at least one special character."

    return True, "Password is valid."
