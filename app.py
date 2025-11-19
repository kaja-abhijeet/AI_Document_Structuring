import streamlit as st
import pandas as pd
import os
from io import BytesIO

st.set_page_config(
    page_title="AI Document Structuring Demo",
    layout="wide",
    page_icon="📄"
)

st.title("📄 AI-Powered Document Structuring Demo")
st.write("This demo shows the structured output extracted from your PDF using an AI model.")

uploaded_file = st.file_uploader("Upload a PDF to preview the processed output", type=["pdf"])

if uploaded_file:
    st.success("PDF uploaded! Displaying processed structured output...")

    try:
        if not os.path.exists("Output.xlsx"):
            st.error("❌ ERROR: Output.xlsx not found in this folder.")
            st.stop()

        df = pd.read_excel("Output.xlsx")

        st.subheader("📊 Extracted Structured Data")
        st.dataframe(df, use_container_width=True)

        # -----------------------------
        # FIX: Convert to Excel in memory
        # -----------------------------
        buffer = BytesIO()
        df.to_excel(buffer, index=False, engine='openpyxl')
        buffer.seek(0)

        st.download_button(
            label="⬇️ Download Output.xlsx",
            data=buffer,
            file_name="Output.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    except Exception as e:
        st.error("❌ Failed to load Output.xlsx:")
        st.error(str(e))
        st.stop()

else:
    st.info("Please upload a PDF to view the structured data preview.")
