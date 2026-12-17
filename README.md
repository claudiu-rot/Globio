# Globio (nume de lucru: Tavio)

Platformă B2B2C pentru agenții de turism, cu agent AI, integrată cu API-ul MementoHub Sphinx prin tour-operator.

## Structură
- `web/index.html` – pagina turistului (glob cu relief, benzi cu locuri și oferte, formular „Cere o ofertă”), brand „Attitude Travel”.
- `web/relief-data.js` – textura de relief (opțională; fără ea pagina arată cu uscat plat).

Pentru test local: deschide `web/index.html` în browser (are nevoie de internet pentru d3, hărți și fonturi).

## Reguli
- Platforma nu rezervă nimic fără acordul agentului; butonul „Rezervă” doar notifică agentul.
- Nu se salvează imagini cu documente; OCR doar cu acord și validare de către utilizator.
- Fără secrete în repo: parole, chei API și date de acces Sphinx stau în `.env` pe server (vezi `.env.example`).
