# Globio (nume de lucru: Globio)

Platformă B2B2C pentru agenții de turism, cu agent AI, integrată cu API-ul MementoHub Sphinx prin tour-operator.

## Structură
- `dashboard/index.html` – panoul de administrare al platformei (adresa: `domeniu.ro/dashboard/`). Schiță cu date de exemplu; în varianta reală stă după autentificare.
- `admin/index.html` – pagina de admin a agenției (pe domeniul agenției: `/admin`). Cereri, notificări, vacanțe de grup, oferte speciale, setări. Schiță cu date de exemplu.
- `index.html` – pagina turistului (glob cu relief, benzi cu locuri și oferte, formular „Cere o ofertă”), brand „Attitude Travel”.

- `cont/index.html` – contul turistului (`/cont/`): rezervări, istoric (cereri, oferte, vacanțe trecute), setări cu numărul de WhatsApp și acordul pentru mesaje. Se intră din butonul „Intră în cont” de pe pagina turistului (email + parolă, pe care browserul o ține minte; sau Google; sau link pe email). În schiță intrarea e simulată în browser.

- `relief/` – harta cu relief a globului (imagini WebP: una mică pentru tot globul, bucăți cu detaliu aduse doar la zoom). Cum s-a făcut: `tools/relief/`.

Pentru test local: pornește un server în folder (`python3 -m http.server`) și deschide `http://localhost:8000/`. Deschis direct ca fișier, relieful nu apare (browserul nu dă voie la imagini locale în WebGL). Are nevoie de internet pentru d3, hărți și fonturi.

## Reguli
- Platforma nu rezervă nimic fără acordul agentului; butonul „Rezervă” doar notifică agentul.
- Nu se salvează imagini cu documente; OCR doar cu acord și validare de către utilizator.
- Fără secrete în repo: parole, chei API și date de acces Sphinx stau în `.env` pe server (vezi `.env.example`).
