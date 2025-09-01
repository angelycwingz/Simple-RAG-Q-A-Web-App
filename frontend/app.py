import streamlit as st
import requests
import os

BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="Simple RAG Q&A App")
st.title("📄 Simple RAG Document Q&A App")
st.write("Upload a text document below. Then ask a question and get an answer from the most relevant passage!")

# Track uploaded files in session
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

st.subheader("Step 1: Upload Document")
uploaded_file = st.file_uploader("Choose a .txt or .md file", type=["txt", "md"])
if st.button("Upload") and uploaded_file:
    with st.spinner("uploading...."):
        try: 
            files = {"file": (uploaded_file.name, uploaded_file.read())}
            resp = requests.post(f"{BACKEND_URL}/upload_doc", files=files)
            if resp.status_code == 200:
                st.success(f"Uploaded: {uploaded_file.name}")
                if uploaded_file.name not in st.session_state.uploaded_files:
                    st.session_state.uploaded_files.append(uploaded_file.name)
            else: 
                st.error(f"Error: {resp.status_code} {resp.text}")

        except Exception as e:
            st.error(f"Upload failed: {e}")


if st.session_state.uploaded_files:
    st.info(f"Uploaded files: {', '.join(st.session_state.uploaded_files)}")


st.subheader("Step 2: Ask a Question")

if st.session_state.uploaded_files:
    selected_file = st.selectbox("Select document to query:", st.session_state.uploaded_files)

    question = st.text_area("Enter your question:", height=50)

    if st.button("Ask") and question.strip():
        with st.spinner("Retrieving answer...."):
            try: 
                payload = {"question": question , "filename": selected_file}
                resp = requests.post(f"{BACKEND_URL}/ask_question", json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    st.success("Answer:")
                    st.write(data["answer"])
                    st.markdown("**Relevant context:**")
                    st.write(data["context"])
                else: 
                    st.error(f"Error: {resp.status_code} {resp.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
else:
    st.warning("Please upload at least one document before asking questions.")

# Footer
st.markdown("---")
st.caption("Powered by FastAPI + Streamlit | Step-by-step Document Q&A RAG App")