"""Streamlit interface for the semantic search engine over tickets."""
import streamlit as st

import config
import database
import search_engine

st.set_page_config(
    page_title="Ticket search",
    page_icon="🔍",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Sidebar: info and actions
with st.sidebar:
    st.title("🔍 Search engine")
    st.caption("Semantic search over the ticketing knowledge base")
    st.divider()
    num_tickets = len(database.get_all_tickets())
    st.metric("Indexed tickets", num_tickets)
    if st.button("🔄 Rebuild index"):
        with st.spinner("Recomputing embeddings..."):
            n = search_engine.rebuild_embeddings()
        st.success(f"Index updated: {n} documents")
        st.rerun()
    st.divider()
    st.caption("Search by concept, not just keywords. E.g. \"can't log in\", \"wrong invoice\", \"slow system\".")

# Main: search bar and results
st.title("Smart ticket search")
st.markdown("Enter a question or a description of the issue. Results are ranked by **semantic similarity**.")

query = st.text_input(
    "What are you looking for?",
    placeholder="e.g. login issue, wrong invoice, slow upload...",
    label_visibility="collapsed",
)

if query.strip():
    with st.spinner("Searching..."):
        results = search_engine.search(query.strip(), top_k=config.TOP_K_RESULTS)

    if not results:
        st.info("No tickets in the database. Run `python seed_data.py` first to load sample data.")
    else:
        st.subheader(f"Results ({len(results)})")
        for i, (ticket, score) in enumerate(results, 1):
            with st.container():
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"**#{ticket['id']}** {ticket['title']}")
                    desc = ticket.get("description") or ""
                    st.caption(desc[:200] + ("..." if len(desc) > 200 else ""))
                    st.write(
                        f"`{ticket.get('category', '-')}` · `{ticket.get('status', '-')}` · `{ticket.get('priority', '-')}`"
                    )
                with col2:
                    st.metric("Similarity", f"{score:.2f}")
                st.divider()

else:
    st.info("👆 Type a query in the search bar above to search tickets.")
    if num_tickets == 0:
        st.warning("The database is empty. Run `python seed_data.py` from the project folder to load sample tickets.")
