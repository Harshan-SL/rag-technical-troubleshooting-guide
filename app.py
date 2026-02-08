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
<<<<<<< HEAD
st.caption("Offline RAG • TF-IDF based • Error Log Compression (85%+) • Query Tracking")
=======
st.caption("Offline RAG • TF-IDF based • No external models")
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f

# -------------------------------
# Load RAG (cached)
# -------------------------------
@st.cache_resource
def load_rag():
    return ITTroubleshootingRAG()

rag = load_rag()

# -------------------------------
<<<<<<< HEAD
# Sidebar: Metrics Dashboard
# -------------------------------
with st.sidebar:
    st.header("📊 Metrics Dashboard")
    
    if st.button("🔄 Refresh Stats", use_container_width=True):
        st.rerun()
    
    try:
        stats = rag.metrics.get_stats() if rag.metrics else {}
        
        if stats:
            st.metric("Total Queries", stats.get("total_queries", 0))
            st.metric("Success Rate", f"{stats.get('success_rate_pct', 0):.1f}%")
            st.metric("Avg Response Time", f"{stats.get('avg_response_time_ms', 0):.0f} ms")
            
            st.divider()
            st.subheader("🗜️ Log Compression")
            compression = stats.get('avg_compression_ratio_pct', 0)
            st.metric(
                "Avg Compression", 
                f"{compression:.1f}%",
                delta=f"{compression - 85:.1f}% vs target" if compression else None
            )
        else:
            st.info("No metrics yet. Start troubleshooting!")
            
    except Exception as e:
        st.warning("Metrics unavailable")
    
    st.divider()

# -------------------------------
# Main Interface
# -------------------------------
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Describe your issue")

with col2:
    st.caption("💡 Tip: Include error codes or symptoms")
=======
# Input section
# -------------------------------
st.subheader("Describe your issue")
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f

error_description = st.text_input(
    "Issue summary",
    placeholder="e.g. Application cannot connect to database"
)

error_log = st.text_area(
    "Error log (optional)",
<<<<<<< HEAD
    placeholder="Paste verbose logs here… (up to 10,000 lines will be compressed)",
=======
    placeholder="Paste logs here…",
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
    height=200
)

# -------------------------------
# Action
# -------------------------------
<<<<<<< HEAD
if st.button("🔍 Troubleshoot", use_container_width=True, type="primary"):
    if not error_description.strip():
        st.warning("Please enter an issue description.")
    else:
        with st.spinner("Analyzing error patterns and searching knowledge base..."):
=======
if st.button("🔍 Troubleshoot", use_container_width=True):
    if not error_description.strip():
        st.warning("Please enter an issue description.")
    else:
        with st.spinner("Analyzing and searching knowledge base..."):
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
            result = rag.troubleshoot(
                description=error_description,
                error_log=error_log
            )

<<<<<<< HEAD
        st.success(f"✅ Analysis complete in {result['response_time_ms']:.0f}ms")
=======
        st.success("Troubleshooting complete!")
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f

        # -------------------------------
        # Display compressed log
        # -------------------------------
        if result["compressed_log"]:
<<<<<<< HEAD
            with st.expander("📉 Compressed Error Log (ScaleDown)"):
                original_lines = len(error_log.split('\n')) if error_log else 0
                compressed_lines = len(result["compressed_log"].split('\n'))
                compression_pct = (1 - compressed_lines / original_lines) * 100 if original_lines > 0 else 0
                
                st.caption(f"Original: {original_lines} lines → Compressed: {compressed_lines} lines ({compression_pct:.1f}% reduction)")
=======
            with st.expander("📉 Compressed Error Log"):
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
                st.code(result["compressed_log"], language="text")

        # -------------------------------
        # Display results
        # -------------------------------
        st.subheader("🎯 Recommended Solutions")

        if not result["results"]:
<<<<<<< HEAD
            st.info("No relevant solutions found in knowledge base.")
            st.caption("💡 Try: Rephrasing query, adding error codes, or checking related errors")
        else:
            for idx, res in enumerate(result["results"], 1):
                meta = res["metadata"]
                score = res["similarity"]
                
                # Color code by confidence
                if score >= 0.8:
                    confidence = "🟢 High"
                elif score >= 0.6:
                    confidence = "🟡 Medium"
                else:
                    confidence = "🟠 Low"

                with st.expander(
                    f"#{idx} {meta['title']} • {confidence} Confidence ({score:.1%})",
=======
            st.info("No relevant solutions found.")
        else:
            for idx, res in enumerate(result["results"], 1):
                meta = res["metadata"]

                with st.expander(
                    f"#{idx} {meta['title']}  "
                    f"(Score: {res['similarity']:.3f})",
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
                    expanded=(idx == 1)
                ):
                    st.markdown(f"**Error Code:** `{meta['error_code'] or 'N/A'}`")
                    st.markdown(f"**Symptoms:** {meta['symptoms'] or 'N/A'}")

<<<<<<< HEAD
                    st.markdown("### 📋 Solution Steps")
                    st.code(res["document"], language="text")

                    if meta.get("related_errors"):
                        st.markdown(f"**🔗 Related Errors:** {meta['related_errors']}")
                    
                    # Feedback buttons
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button(f"👍 Helpful", key=f"helpful_{idx}"):
                            st.success("Feedback recorded!")
                    with col_b:
                        if st.button(f"👎 Not Helpful", key=f"not_helpful_{idx}"):
                            st.info("Feedback recorded. We'll improve!")
=======
                    st.markdown("### Solution Details")
                    st.code(res["document"], language="text")

                    if meta.get("related_errors"):
                        st.markdown(
                            f"**Related Errors:** {meta['related_errors']}"
                        )
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
<<<<<<< HEAD

footer_cols = st.columns(3)
with footer_cols[0]:
    st.caption("🏗️ **Architecture:** RAG + TF-IDF + ScaleDown Compression")
with footer_cols[1]:
    st.caption("📊 **Features:** Pattern Matching • Step-by-Step Solutions • Query Tracking")
with footer_cols[2]:
    st.caption("🚀 **Roadmap:** Slack Bot • Multi-source KB • LLM Integration")
=======
st.caption("Built with Streamlit • Offline • Extendable to FastAPI or embeddings later")
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
