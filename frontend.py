#Step3: Build Streamlit frontend
import streamlit as st
import pandas as pd
from main import get_data_from_database

st.set_page_config(
    page_title="AI Data Analyst 2.0",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Data Analyst 2.0")
st.markdown("Ask questions about your data in natural language.")

user_query = st.text_area("💬 Enter your question:", placeholder="e.g., Total products sold in 2025")

if st.button("Analyze"):
    if user_query.strip() == "":
        st.warning("Please enter a question to analyze.")
    else:
        with st.spinner("Analyzing your query..."):
            col_names, database_response = get_data_from_database(user_query)

        st.success("✅ Analysis complete!")

        if database_response:
            df = pd.DataFrame(database_response, columns=col_names)

            st.subheader("📊 Query Result")
            st.dataframe(df)

            # Auto chart
            import numpy as np
            num_cols = df.select_dtypes(include=[np.number]).columns

            if len(num_cols) >= 1:
                y_col = num_cols[0]
                x_candidates = [c for c in df.columns if c != y_col]
                
                if x_candidates:
                    x_col = x_candidates[0]
                    st.subheader("📈 Auto-Generated Chart")
                    st.bar_chart(df.set_index(x_col)[y_col])

st.markdown("""
    <style>
    textarea {
        font-size: 16px !important;
    }
    </style>
""", unsafe_allow_html=True)
