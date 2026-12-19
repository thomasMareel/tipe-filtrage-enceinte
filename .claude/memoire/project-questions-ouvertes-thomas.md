---
name: project-questions-ouvertes-thomas
description: "Où vivent les décisions et questions en attente de Thomas, et la règle : ne jamais geler une décision à sa place"
metadata:
  type: project
  modified: 2026-12-19
---

Le projet attend surtout des **informations et décisions qui n'appartiennent
qu'à Thomas**. Elles vivent dans le dépôt, pas ici :

- `DECISIONS-PHASE-0.md` — le registre des décisions (D1 à D12), avec son
  **tableau de bord** (fait foi). Leur état se lit là et, en résumé, dans
  `ETAT.md` § 5 : **ne pas le recopier ici** (la liste tenue dans cette fiche
  jusqu'au 15/11/2026 avait vieilli dès le 09/12).
- `ETAT.md` § 4 — ce que Thomas doit trancher.
- `CLAUDE.md` § Données encore à confirmer.

**Why:** Produire de la théorie sans ces réponses serait du churn ; et une
décision gelée par Claude à la place de Thomas ruinerait l'argument « critères
gelés avant les mesures ».

**How to apply:** À chaque reprise : `git pull`, relire le tableau de bord de
`DECISIONS-PHASE-0.md`, rappeler à Thomas ce qui reste ouvert plutôt que
d'avancer sur des hypothèses. Une décision n'est gelée que **datée et signée
dans le registre** ; une décision prise propage ensuite partout
(`PARCOURS.md` T-E3), y compris dans `analyse/criteres_geles.json` (D2 et D8 y
sont reportées depuis le 15/11/2026 ; une décision **provisoire** comme D6 y reste
non gelée). Quand Thomas répond en séance, consigner aussitôt sa réponse au
registre avec la date et « décidée par : Thomas », et laisser **sa** signature et
**son** motif en placeholder : ne jamais les écrire à sa place. Quand il retient
une définition **proposée par Claude** (cas du terme par voie de D5, 19/12/2026),
l'écrire tel quel au registre et au carnet de bord IA : la décision est la sienne,
la proposition ne l'est pas.
