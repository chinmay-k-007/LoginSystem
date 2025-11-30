import streamlit as st

# Hardcoded user credentials for demonstration purposes
USERS = {
    "admin": "password123",
    "user1": "secret",
    "guest": "guestpass"
}

# --- Initialization ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'username' not in st.session_state:
    st.session_state['username'] = None

def login(username, password):
    """Checks credentials against the USERS dictionary."""
    if username in USERS and USERS[username] == password:
        st.session_state['logged_in'] = True
        st.session_state['username'] = username
        # Rerun the app to switch to the logged-in view
        st.rerun()
    else:
        st.error("Invalid username or password")

def logout():
    """Resets the session state and logs the user out."""
    st.session_state['logged_in'] = False
    st.session_state['username'] = None
    st.info("You have been logged out.")
    # Rerun the app to switch to the login view
    st.rerun()

def main_app():
    """Content displayed when the user is logged in."""
    st.title(f"Welcome, {st.session_state['username']}! 🎉")
    st.markdown("""
        This is the main application content, only visible after a successful login.
        
        You could place dashboards, forms, data visualizations, or other tools here.
    """)
    st.success(f"Access granted to user: **{st.session_state['username']}**")

    # Logout Button placed at the sidebar for convenience
    st.sidebar.button("Logout", on_click=logout, type="primary")

def login_form():
    """Displays the login form."""
    st.title("Secure Login System")
    st.info("Use one of the following accounts: `admin/password123` or `user1/secret`")

    # Use a form container for better input grouping and handling
    with st.form(key='login_form'):
        st.markdown("### Enter Credentials")
        
        # Input fields
        username_input = st.text_input("Username", key="username_key")
        password_input = st.text_input("Password", type="password", key="password_key")
        
        # Submit button
        submit_button = st.form_submit_button(label='Login', type="primary")

        if submit_button:
            # Check the login credentials when the button is clicked
            login(username_input, password_input)

# --- Main Application Logic Flow ---

if st.session_state['logged_in']:
    main_app()
else:
    login_form()

# Style improvements for the overall look
st.markdown("""
<style>
    /* Center the main content column slightly */
    .stApp {
        padding-top: 2rem;
    }
    /* Style the main title */
    .stApp > header {
        background-color: transparent;
    }
    h1 {
        color: #007bff;
        text-align: center;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)