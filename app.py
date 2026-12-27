
import os

import streamlit as st

from rag_utility import process_document_to_chroma_db, answer_question


# set the working directory
working_dir = os.path.dirname(os.path.abspath((__file__)))

#st.title("🦙 FCT(openai/gpt-oss-120b)--Document RAG")
st.title("🧠 FCT DocuMind")
st.subheader("Fortune Cloud Technology")
st.caption(
    "Enterprise AI-Powered Document Intelligence | "
    "GPT-OSS 120B | LangChain | ChromaDB"
)
st.markdown("""
📚 Upload your documents, ask questions related to your files
or general topics, and get intelligent AI-powered responses
using GPT-OSS 120B and RAG technology.
""")
# file uploader widget
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is not None:
    # define save path
    save_path = os.path.join(working_dir, uploaded_file.name)
    #  save the file
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    process_document = process_document_to_chroma_db(uploaded_file.name)
    st.info("Document Processed Successfully")

# text widget to get user input
user_question = st.text_area("Ask your question about the document or anything else")

if st.button("Answer"):

    answer = answer_question(user_question)

    st.markdown("### Response of your question")
    st.markdown(answer)