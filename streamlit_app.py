import streamlit as st

from query import answer
from services.retriever import retrieve
import services.retriever as retriever_service
import services.vector_store as vector_store
import services.resume_utils as resume_utils

st.set_page_config(page_title="Resume RAG Chat", page_icon="📄")
st.title("Resume RAG Assistant")
st.write("Ask questions about the uploaded resumes.")

question = st.text_input("Question")
debug = st.checkbox("Show retrieved documents and debug info")

if st.button("Ask") and question:
    with st.spinner("Searching resumes..."):
        docs = retrieve(question)
        # Show only the final concise answer per user request
        response = answer(question, docs=docs, only_answer=True)

    if debug:
        st.subheader("Retrieved Documents")
        names = resume_utils.get_display_names(vector_store.documents)
        for d in docs:
            try:
                idx = vector_store.documents.index(d)
            except ValueError:
                idx = -1
            name = names[idx] if idx >= 0 and idx < len(names) else "<unknown>"
            st.markdown(f"**Doc idx:** {idx} — **Name:** {name}")
            st.code(d[:1000])
        st.subheader("Retrieval Info")
        info = getattr(retriever_service, 'last_info', None)
        st.write(info)

    st.success("Answer")
    st.write(response)
