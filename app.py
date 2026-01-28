"""Interfaccia Streamlit per il motore di ricerca semantica sui ticket."""
import streamlit as st

import config
import database
import search_engine

st.set_page_config(
    page_title="Ricerca ticket",
    page_icon="🔍",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Sidebar: info e azioni
with st.sidebar:
    st.title("🔍 Motore di ricerca")
    st.caption("Ricerca semantica sulla base documentale di ticketing")
    st.divider()
    num_tickets = len(database.get_all_tickets())
    st.metric("Ticket indicizzati", num_tickets)
    if st.button("🔄 Ricostruisci indice"):
        with st.spinner("Ricalcolo embeddings..."):
            n = search_engine.rebuild_embeddings()
        st.success(f"Indice aggiornato: {n} documenti")
        st.rerun()
    st.divider()
    st.caption("Cerca per concetto, non solo per parole chiave. Es: \"non riesco ad accedere\", \"fattura sbagliata\", \"lentezza\".")

# Main: barra di ricerca e risultati
st.title("Ricerca intelligente sui ticket")
st.markdown("Inserisci una domanda o una descrizione del problema. I risultati sono ordinati per **similarità semantica**.")

query = st.text_input(
    "Cosa stai cercando?",
    placeholder="es. problema di login, fattura errata, upload lento...",
    label_visibility="collapsed",
)

if query.strip():
    with st.spinner("Ricerca in corso..."):
        results = search_engine.search(query.strip(), top_k=config.TOP_K_RESULTS)

    if not results:
        st.info("Nessun ticket nel database. Esegui prima `python seed_data.py` per caricare dati di esempio.")
    else:
        st.subheader(f"Risultati ({len(results)})")
        for i, (ticket, score) in enumerate(results, 1):
            with st.container():
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"**#{ticket['id']}** {ticket['titolo']}")
                    st.caption(ticket["descrizione"][:200] + ("..." if len(ticket.get("descrizione", "") or "") > 200 else ""))
                    st.write(
                        f"`{ticket.get('categoria', '-')}` · `{ticket.get('stato', '-')}` · `{ticket.get('priorita', '-')}`"
                    )
                with col2:
                    st.metric("Similarità", f"{score:.2f}")
                st.divider()

else:
    st.info("👆 Scrivi una query nella barra sopra per cercare tra i ticket.")
    if num_tickets == 0:
        st.warning("Il database è vuoto. Esegui `python seed_data.py` dalla cartella del progetto per caricare ticket di esempio.")
