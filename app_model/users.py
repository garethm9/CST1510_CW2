import sqlite3
import bcrypt
import os

from PIL import Image, ImageDraw, ImageFont


#Profile pictures 

PROFILE_FOLDER = "profile_pictures"
os.makedirs(PROFILE_FOLDER, exist_ok=True)


def generate_avatar(username, user_id):
    """Generate a profile picture using the user's initials."""

    initials = "".join(
        word[0].upper()
        for word in username.strip().split()[:2]
    ) or "U"

    # Create image
    image = Image.new("RGB", (200, 200), "#2563EB")
    draw = ImageDraw.Draw(image)

    # Font
    font = ImageFont.truetype(
        "DejaVuSans-Bold.ttf", 65
    )

    bbox = draw.textbbox((0, 0), initials, font=font)

    x = (200 - (bbox[2] - bbox[0])) / 2
    y = (200 - (bbox[3] - bbox[1])) / 2 - bbox[1]

    draw.text((x, y), initials, fill="white", font=font)

    # Save image using user ID
    path = os.path.join(
        PROFILE_FOLDER,
        f"user_{user_id}.png"
    )

    image.save(path)

    return path


# ---- passwords (Week 9) -----------------------------------------------------

def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


# ---- SQL: create, read, update, delete -------------------------------------

def add_user(conn, username, password_hash, role="user"):
    """INSERT one user."""
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO users (username, password_hash, role)
        VALUES (?, ?, ?)
        """,
        (username, password_hash, role),
    )

    user_id = cur.lastrowid

    # Generate default profile picture
    avatar_path = generate_avatar(username, user_id)

    cur.execute(
        """
        UPDATE users
        SET profile_picture = ?
        WHERE id = ?
        """,
        (avatar_path, user_id)
    )

    conn.commit()


def get_user(conn, username):
    """SELECT one user."""
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    return cur.fetchone()


def get_all_users(conn):
    """SELECT every user."""
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")

    return cur.fetchall()


def update_role(conn, username, new_role):
    """UPDATE one user's role."""
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET role = ? WHERE username = ?",
        (new_role, username)
    )

    conn.commit()


def delete_user(conn, username):
    """DELETE one user."""
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )

    conn.commit()


#Update profile picture

def update_profile_picture(conn, username, picture_path):
    """Update a user's profile picture."""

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


# ---- register and log in ---------------------------------------------------

def register_user(conn, username, password):
    """Add a new user. Returns (True or False, a message)."""

    username = username.strip()

    if username == "":
        return False, "Username cannot be empty."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    try:
        add_user(conn, username, generate_hash(password))

    except sqlite3.IntegrityError:
        return False, "That username is already taken."

    return True, "Registered. You can log in now."


def login_user(conn, username, password):
    """Check username and password."""

    user = get_user(conn, username.strip())

    if user is not None and is_valid_hash(password, user[2]):
        return True, "Welcome back!"

    return False, "Wrong username or password."


# ---- Migration -------------------------------------------------------------

def migrate_users_file(conn, path):
    """Copy users from the Week 9 users.txt into the database."""

    if not path.exists():
        return 0

    added = 0

    with open(path, "r") as file:
        for line in file:

            name, password_hash = line.strip().split(",", 1)

            if get_user(conn, name) is None:

                add_user(conn, name, password_hash)
                added += 1

    return added
