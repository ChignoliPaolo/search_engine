"""Popola il database con ticket di esempio."""
import database

# Ticket di esempio (supporto, bug, feature, accessi, fatturazione, ecc.)
TICKETS = [
    {
        "titolo": "Errore login con password scaduta",
        "descrizione": "L'utente non riesce ad accedere perché la password è scaduta. Messaggio generico senza link per reset.",
        "categoria": "Accessi",
        "stato": "Aperto",
        "priorita": "Alta",
    },
    {
        "titolo": "Reset password non inviata",
        "descrizione": "Cliccando 'Password dimenticata' non arriva nessuna email. Controllare SMTP e coda invii.",
        "categoria": "Accessi",
        "stato": "In lavorazione",
        "priorita": "Alta",
    },
    {
        "titolo": "Fattura errata per il mese di gennaio",
        "descrizione": "La fattura mostra importi sbagliati e righe duplicate. Cliente richiede correzione.",
        "categoria": "Fatturazione",
        "stato": "Aperto",
        "priorita": "Alta",
    },
    {
        "titolo": "Come scaricare la fattura in PDF",
        "descrizione": "L'utente chiede dove trovare il pulsante per scaricare la fattura in formato PDF dall'area clienti.",
        "categoria": "Fatturazione",
        "stato": "Chiuso",
        "priorita": "Bassa",
    },
    {
        "titolo": "Timeout durante upload file grandi",
        "descrizione": "Caricamento file superiori a 50MB fallisce con timeout dopo circa 2 minuti. Riproducibile sempre.",
        "categoria": "Bug",
        "stato": "In lavorazione",
        "priorita": "Alta",
    },
    {
        "titolo": "Dashboard non si aggiorna in tempo reale",
        "descrizione": "I dati della dashboard restano vecchi fino a refresh manuale. Servirebbe aggiornamento automatico ogni minuto.",
        "categoria": "Bug",
        "stato": "Aperto",
        "priorita": "Media",
    },
    {
        "titolo": "Richiesta export report in Excel",
        "descrizione": "Il cliente chiede la possibilità di esportare i report mensili in formato Excel oltre al CSV attuale.",
        "categoria": "Richiesta funzionalità",
        "stato": "Aperto",
        "priorita": "Media",
    },
    {
        "titolo": "Permessi insufficienti per modulo ordini",
        "descrizione": "Ruolo 'Operatore' non vede il modulo ordini nonostante i permessi siano stati assegnati. Verificare cache permessi.",
        "categoria": "Accessi",
        "stato": "In lavorazione",
        "priorita": "Alta",
    },
    {
        "titolo": "Doppia fattura per stesso periodo",
        "descrizione": "Sistema ha generato due fatture per lo stesso periodo. Una va stornata.",
        "categoria": "Fatturazione",
        "stato": "Chiuso",
        "priorita": "Alta",
    },
    {
        "titolo": "Lentezza apertura elenco ticket",
        "descrizione": "Con più di 500 ticket l'elenco impiega 10+ secondi ad aprirsi. Ottimizzare query e paginazione.",
        "categoria": "Performance",
        "stato": "Aperto",
        "priorita": "Media",
    },
    {
        "titolo": "Errore 500 su pagina profilo utente",
        "descrizione": "In produzione, la pagina profilo utente restituisce 500. Log: NullPointerException nel servizio profilo.",
        "categoria": "Bug",
        "stato": "Aperto",
        "priorita": "Alta",
    },
    {
        "titolo": "Integrazione API con sistema esterno",
        "descrizione": "Richiesta documentazione e endpoint per integrare il nostro sistema con il loro ERP tramite API REST.",
        "categoria": "Richiesta funzionalità",
        "stato": "In lavorazione",
        "priorita": "Media",
    },
    {
        "titolo": "Blocco account dopo troppi tentativi login",
        "descrizione": "Dopo 5 tentativi errati l'account viene bloccato. L'utente chiede come sbloccarlo senza chiamare il supporto.",
        "categoria": "Accessi",
        "stato": "Chiuso",
        "priorita": "Bassa",
    },
    {
        "titolo": "Notifiche email non ricevute",
        "descrizione": "Le notifiche per nuovi commenti sui ticket non arrivano. Controllare impostazioni notifiche e server mail.",
        "categoria": "Notifiche",
        "stato": "Aperto",
        "priorita": "Media",
    },
    {
        "titolo": "Aumento limite storage per piano Enterprise",
        "descrizione": "Il cliente Enterprise chiede di aumentare il limite di storage da 100GB a 500GB come da contratto.",
        "categoria": "Fatturazione",
        "stato": "In lavorazione",
        "priorita": "Media",
    },
]


def run():
    database.init_db()
    existing = database.get_all_tickets()
    if existing:
        print(f"Database già popolato ({len(existing)} ticket). Nessun inserimento.")
        return
    for t in TICKETS:
        database.insert_ticket(
            titolo=t["titolo"],
            descrizione=t["descrizione"],
            categoria=t["categoria"],
            stato=t["stato"],
            priorita=t["priorita"],
        )
    print(f"Inseriti {len(TICKETS)} ticket di esempio.")


if __name__ == "__main__":
    run()
