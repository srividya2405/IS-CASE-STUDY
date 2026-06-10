import streamlit as st
import sqlite3
import bcrypt

# Database Connection
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

st.title("🏦 Secure Online Banking Login")

menu = ["Register", "Login"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- REGISTER ----------------

if choice == "Register":

    st.subheader("Create Account")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        try:
            cursor.execute(
                "INSERT INTO users VALUES (?, ?)",
                (username, hashed_password)
            )

            conn.commit()

            st.success("Account Created Successfully!")

        except:
            st.error("Username already exists!")

# ---------------- LOGIN ----------------

elif choice == "Login":

    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        cursor.execute(
            "SELECT * FROM users WHERE username=?",
            (username,)
        )

        user = cursor.fetchone()

        if user:

            stored_password = user[1]

            if bcrypt.checkpw(
                password.encode(),
                stored_password
            ):

                st.success("Login Successful!")

                st.subheader("🏦 Banking Dashboard")

                st.write("Welcome,", username)

                st.info("Account Balance: ₹50,000")

            else:
                st.error("Incorrect Password")

        else:
            st.error("User Not Found")