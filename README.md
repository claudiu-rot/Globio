# Globio (nume de lucru: Globio)

Platformă B2B2C pentru agenții de turism, cu agent AI, integrată cu API-ul MementoHub Sphinx prin tour-operator.

## Structură
- `dashboard/index.html` – panoul de administrare al platformei (adresa: `domeniu.ro/dashboard/`). Schiță cu date de exemplu; în varianta reală stă după autentificare.
- `admin/index.html` – pagina de admin a agenției (pe domeniul agenției: `/admin`). Cereri, notificări, vacanțe de grup, oferte speciale, setări. Schiță cu date de exemplu.
- `index.html` – pagina turistului (glob cu relief, benzi cu locuri și oferte, formular „Cere o ofertă”), brand „Attitude Travel”.

Pentru test local: deschide `index.html` în browser (are nevoie de internet pentru d3, hărți și fonturi).

## Reguli
- Platforma nu rezervă nimic fără acordul agentului; butonul „Rezervă” doar notifică agentul.
- Nu se salvează imagini cu documente; OCR doar cu acord și validare de către utilizator.
- Fără secrete în repo: parole, chei API și date de acces Sphinx stau în `.env` pe server (vezi `.env.example`).
