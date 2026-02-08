import streamlit as st
from rag import ITTroubleshootingRAG


# -------------------------------
# Page config
# -------------------------------
st.set_page_config(
    page_title="IT Troubleshooting Assistant",
    page_icon="🛠️",
    layout="wide"
)

st.title("🛠️ IT Troubleshooting Assistant")
st.caption("Offline RAG • TF-IDF based • No external models")

# -------------------------------
# Load RAG (cached)
# -------------------------------
@st.cache_resource
def load_rag():
    return ITTroubleshootingRAG()

rag = load_rag()

# -------------------------------
# Input section
# -------------------------------
st.subheader("Describe your issue")

error_description = st.text_input(
    "Issue summary",
    placeholder="e.g. Application cannot connect to database"
)

error_log = st.text_area(
    "Error log (optional)",
    placeholder="Paste logs here…",
    height=200
)

# -------------------------------
# Action
# -------------------------------
if st.button("🔍 Troubleshoot", use_container_width=True):
    if not error_description.strip():
        st.warning("Please enter an issue description.")
    else:
        with st.spinner("Analyzing and searching knowledge base..."):
            result = rag.troubleshoot(
                description=error_description,
                error_log=error_log
            )

        st.success("Troubleshooting complete!")

        # -------------------------------
        # Display compressed log
        # -------------------------------
        if result["compressed_log"]:
            with st.expander("📉 Compressed Error Log"):
                st.code(result["compressed_log"], language="text")

        # -------------------------------
        # Display results
        # -------------------------------
        st.subheader("🎯 Recommended Solutions")

        if not result["results"]:
            st.info("No relevant solutions found.")
        else:
            for idx, res in enumerate(result["results"], 1):
                meta = res["metadata"]

                with st.expander(
                    f"#{idx} {meta['title']}  "
                    f"(Score: {res['similarity']:.3f})",
                    expanded=(idx == 1)
                ):
                    st.markdown(f"**Error Code:** `{meta['error_code'] or 'N/A'}`")
                    st.markdown(f"**Symptoms:** {meta['symptoms'] or 'N/A'}")

                    st.markdown("### Solution Details")
                    st.code(res["document"], language="text")

                    if meta.get("related_errors"):
                        st.markdown(
                            f"**Related Errors:** {meta['related_errors']}"
                        )

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption("Built with Streamlit • Offline • Extendable to FastAPI or embeddings later")
