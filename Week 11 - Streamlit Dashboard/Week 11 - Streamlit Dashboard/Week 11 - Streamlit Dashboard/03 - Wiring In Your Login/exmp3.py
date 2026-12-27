import bcrypt
import streamlit as st

st.title("Week 11 · Topic 3 — Wiring In Your Login")

# --- Session state initialization ---
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = None


def hash_password(password: str) -> bytes:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())


def register_user(username: str, password: str, users: dict) -> tuple[bool, str]:
    clean_name = username.strip()
    if not clean_name or not password:
        return False, "Username and password are required."
    if clean_name in users:
        return False, f"User '{clean_name}' already exists."
    users[clean_name] = hash_password(password)
    return True, f"Registered {clean_name}."


def login_user(username: str, password: str, users: dict) -> tuple[bool, str]:
    clean_name = username.strip()
    hashed = users.get(clean_name)
    if hashed is None:
        return False, "Invalid username or password."
    if not bcrypt.checkpw(password.encode(), hashed):
        return False, "Invalid username or password."
    return True, f"Welcome back, {clean_name}!"


def require_login() -> None:
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in to see the protected page.")
        st.stop()


# --- Topic 3 Challenge: Register + Login forms before protected content ---
if not st.session_state.logged_in:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Register")
        with st.form("register_form"):
            reg_user = st.text_input("New Username")
            reg_pass = st.text_input("New Password", type="password")
            reg_submitted = st.form_submit_button("Register")

        if reg_submitted:
            ok, msg = register_user(reg_user, reg_pass, st.session_state.users)
            if ok:
                st.success(msg)
            else:
                st.error(msg)

    with col2:
        st.subheader("Login")
        with st.form("login_form"):
            login_user_input = st.text_input("Username")
            login_pass_input = st.text_input("Password", type="password")
            login_submitted = st.form_submit_button("Log In")

        if login_submitted:
            ok, msg = login_user(
                login_user_input, login_pass_input, st.session_state.users
            )
            if ok:
                st.session_state.logged_in = True
                st.session_state.username = login_user_input.strip()
                st.rerun()
            else:
                st.error(msg)

# Gate everything below until logged in
require_login()

# --- Protected content (only shown after successful login) ---
st.success(f"Authenticated as {st.session_state.username}")
st.header("Protected Ops Console")
st.write("Only logged-in users can view this restricted content.")

if st.button("Log Out"):
    st.session_state.logged_in = False
    st.session_state.username = None
    st.rerun()