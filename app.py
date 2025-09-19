import streamlit as st
import string, secrets

st.set_page_config(page_title="Password Generator", page_icon="🔐")

st.title("🔐 Password Generator")

length = st.slider("Length", min_value=6, max_value=64, value=16)
use_upper = st.checkbox("Include UPPERCASE", True)
use_lower = st.checkbox("Include lowercase", True)
use_digits = st.checkbox("Include digits 0-9", True)
use_symbols = st.checkbox("Include symbols", True)

alphabet = ""
if use_upper: alphabet += string.ascii_uppercase
if use_lower: alphabet += string.ascii_lowercase
if use_digits: alphabet += string.digits
if use_symbols: alphabet += "!@#$%^&*()-_=+[]{};:,.?/"

if not alphabet:
    st.error("Select at least one character set.")
else:
    if st.button("Generate"):
        pwd = "".join(secrets.choice(alphabet) for _ in range(length))
        st.code(pwd)
