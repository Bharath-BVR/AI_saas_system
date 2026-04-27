import streamlit as st
import requests

st.set_page_config(page_title="AI Lead System", layout="centered")

# Title
st.title("🚀 AI Lead Processing System")
st.write("Fill the form and generate AI response")

# Inputs
name = st.text_input("Name")
email = st.text_input("Email")
message = st.text_area("Message")

# Button
if st.button("Process Lead"):

    if not name or not email or not message:
        st.warning("⚠️ Please fill all fields")
    else:
        with st.spinner("⏳ Processing with AI..."):

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/lead/process",
                    json={
                        "name": name,
                        "email": email,
                        "message": message
                    }
                )

                if response.status_code == 200:
                    data = response.json()

                    st.success("✅ Done!")

                    st.subheader("🔥 Lead Score")
                    st.info(data["score"])

                    st.subheader("🤖 AI Response")
                    st.write(data["reply"])

                else:
                    st.error("❌ API Error")

            except Exception as e:
                st.error(f"❌ Error: {e}")

# Show something always (IMPORTANT)
st.markdown("---")
st.info("💡 Enter details and click 'Process Lead'")