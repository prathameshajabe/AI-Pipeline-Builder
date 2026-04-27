import streamlit as st
from ai_engine import generate_pipeline

st.title("AI Data Pipeline Builder")
st.write("Describe your data pipeline in plain English")

user_input = st.text_area(
    "What should your pipeline do?",
    placeholder="Example: Load a CSV file, remove duplicates, filter rows where sales > 1000, save to database"
)

if st.button("Generate Pipeline"):
    if user_input:
        with st.spinner("AI is generating your pipeline..."):
            code = generate_pipeline(user_input)
        
        st.success("Pipeline Generated!")
        st.code(code, language="python")
    else:
        st.warning("Please describe your pipeline first!")
