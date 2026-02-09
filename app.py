import streamlit as st
from zxcvbn import zxcvbn

from database import init_db, save_password, get_passwords, delete_password
from generator import generate_password
from ml_model import load_model, predict_password_strength


# Initialize database
init_db()

# Load ML model
model = load_model()


st.title("🔐 AI Password Security Suite")

menu = st.sidebar.selectbox(
    "Choose Feature",
    [
        "Password Strength Checker",
        "AI Password Generator",
        "View Saved Passwords"
    ]
)

# -----------------------------
# PASSWORD STRENGTH CHECKER
# -----------------------------
if menu == "Password Strength Checker":

    password = st.text_input("Enter Password", type="password")

    if password:

        result = zxcvbn(password)

        score = result['score']
        suggestions = result['feedback']['suggestions']
        crack_time = result['crack_times_display']['offline_fast_hashing_1e10_per_second']

        percent = (score + 1) * 20
        st.progress(percent)

        levels = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]
        st.subheader(f"zxcvbn Strength: {levels[score]}")

        st.write("🧠 Crack Time:", crack_time)

        # ML Model Prediction
        ml_prediction = predict_password_strength(model, password)

        if ml_prediction == 1:
            st.success("Strong Password ✅")
        else:
            st.error("Weak Password ❌")

        if suggestions:
            st.write("### Suggestions")
            for s in suggestions:
                st.write("-", s)

# -----------------------------
# PASSWORD GENERATOR
# -----------------------------
elif menu == "AI Password Generator":

    st.subheader("🤖 AI Password Generator")

    length = st.slider("Select Password Length", 8, 24, 12)

    # Store password in session
    if "generated_pwd" not in st.session_state:
        st.session_state.generated_pwd = ""

    if st.button("Generate Password"):
        st.session_state.generated_pwd = generate_password(length)

    # Show generated password
    if st.session_state.generated_pwd:

        pwd = st.session_state.generated_pwd

        st.success(pwd)

        # Strength check
        result = zxcvbn(pwd)
        percent = (result['score'] + 1) * 20
        st.progress(percent)

        levels = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]
        st.write("Strength:", levels[result['score']])

        st.divider()

        # -----------------------------
        # SAVE PASSWORD SECTION
        # -----------------------------
        st.subheader("💾 Save Generated Password")

        name = st.text_input("Enter Password Name")

        if st.button("Save Generated Password"):

            if name:
                save_password(name, pwd)
                st.success("Password saved successfully ✅")

                # Clear session password after saving
                st.session_state.generated_pwd = ""

            else:
                st.error("Please enter password name")


# -----------------------------
# VIEW SAVED PASSWORDS
# -----------------------------
elif menu == "View Saved Passwords":

    st.subheader("📂 Saved Passwords")

    data = get_passwords()

    if data:

        for row in data:

            pid, name, password, created = row

            with st.expander(f"{name}"):

                st.write("Password:", password)
                st.write("Created:", created)

                if st.button(f"Delete {pid}"):
                    delete_password(pid)
                    st.rerun()

    else:
        st.info("No passwords saved yet")
