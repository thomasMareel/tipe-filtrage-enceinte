# TIPE — Filtrage fréquentiel d'une enceinte audio

Présentation reveal.js pour le TIPE session 2027 (2e année de prépa).
Thème national : **Sobriété, efficacité, optimisation**.

**Présentation en ligne :** <https://thomasmareel.github.io/tipe-filtrage-enceinte/>

> **Pivot de sujet (2026-08-04) — v2.** Le sujet initial (« passif ou actif ? »)
> a été recentré sur l'**optimisation du filtre sur la charge réelle Z(f)** :
> mesure d'impédance → identification Thiele-Small (problème inverse) →
> optimisation numérique sous contraintes → validation expérimentale.
> Plan complet : [FEUILLE-DE-ROUTE.md](FEUILLE-DE-ROUTE.md) (quoi et quand) ;
> modèles, montages, incertitudes et cadre SCEI :
> [REFERENCE-TECHNIQUE.md](REFERENCE-TECHNIQUE.md) (comment et pourquoi).
> La v1 est gelée
> dans [`archive-v1/`](archive-v1/) ; les deux présentations de la racine sont
> **refondues en v2** (récit en 4 actes, gabarit SCEI 4/3).
> Actions de terrain, dans l'ordre : [PARCOURS.md](PARCOURS.md) ; gestes de
> laboratoire : [livret de manipulations](protocole/PROTOCOLE-EXPERIENCES.html).

## Objet du projet (v2)

Étude du **raccord fréquentiel à 100 Hz** d'une enceinte fabriquée maison
(un subwoofer pour le grave, deux haut-parleurs médium-aigu).

**Question directrice :** comment concevoir le filtre de raccord pour qu'il
tienne sa cible sur la **charge réelle** — un haut-parleur dont l'impédance
varie fortement avec la fréquence — au moindre coût en composants, en pertes
et en matière ? Le filtre « catalogue » (formules sur 8 Ω résistif) sert de
point de départ à battre ; le filtre **actif** (insensible à Z(f) par
construction) sert de référence.

L'objectif est ramené à des critères objectifs **gelés avant les mesures** :
fidélité de la sommation au raccord, pertes, consommation, coût, matière,
robustesse au niveau d'écoute. Le travail est centré sur l'**électrique** et
l'**expérimental** ; l'acoustique sert de confrontation au réel.

> **Où en est le projet ?** Une seule page le dit : [`ETAT.md`](ETAT.md) (état,
> calendrier recalé, prochaines actions). L'historique daté est dans
> [`JOURNAL.md`](JOURNAL.md) ; l'audit complet du 2 décembre 2026 dans
> [`audit/AUDIT-2026-12-02.md`](audit/AUDIT-2026-12-02.md). Au 2 décembre 2026,
> **aucune mesure n'a encore été faite** et les critères ne sont pas encore signés.

## Les supports

| Fichier | Public | Durée | État |
|---|---|---|---|
| `pre-soutenance.html` | Professeurs (annonce du sujet) | ~5 min, 10 vues | v2, gabarit 4/3 |
| `presentation-finale.html` | Jury TIPE | **15 min d'exposé + 15 min d'entretien** (format SCEI) | v2 + annexes, gabarit 4/3 ; données expérimentales en emplacements réservés |

L'épreuve orale dure **30 minutes** : 15 minutes d'exposé par le candidat, puis
15 minutes d'entretien avec le binôme d'examinateurs. Cible de mise en page :
**16 à 18 vues** d'exposé à 50-55 s chacune ; les annexes, placées après la
conclusion, sont hors chronomètre et servent pendant l'entretien. Le code
Python est annexé après la conclusion **et** apporté en double exemplaire
papier. Le support officiel est un **PDF 4/3 paysage de
5 Mo maximum**, téléversé sur le SCEI et projeté depuis l'ordinateur du jury —
le HTML reveal.js reste un outil de travail et ne sera pas utilisé en salle.
Les deux présentations sont au gabarit 4/3 (1024×768) depuis la refonte v2.

S'y ajoute `presentation-projet.html` (présentation du projet aux professeurs du
18/11/2026, 8 min ; PDF et texte dans `oral/`). Les deux présentations ci-dessus
sont des **maquettes sur données synthétiques** : elles seront reprises quand les
mesures existeront.

`index.html` est une page d'accueil qui pointe vers ces supports. Identité visuelle
**« Blueprint »** (`css/blueprint.css`) ; variante claire pour l'impression
(`css/blueprint-light.css`). Les visuels sont des **schémas SVG** (dont les courbes de
Bode et d'impédance **calculées**) : en v2, les figures sont produites par
`analyse/figures.py` et injectées par marqueurs `<!--FIG:nom-->` ; `_gen.py` est
l'héritage v1. Tout fonctionne **hors-ligne** :
reveal.js, MathJax (SVG) et les polices sont hébergés dans `libs/`. Les **PDF
vectoriels** (sombre) et **PDF clairs** (impression) du dépôt ont été régénérés
le **23/09/2026** : présentation finale 50 pages, **1,80 Mo** pour 5 Mo
autorisés ; pré-soutenance 10 pages, 0,51 Mo (`EXPORT-PDF.md`) — ils sont en
retard sur le HTML depuis le 30/09/2026. Le PDF du livret,
`protocole/PROTOCOLE-EXPERIENCES.pdf` (A4), a été **régénéré le 02/12/2026** : il
porte le câblage arbitré du jig ; **seuls ses groupes A et B s'exécutent en
l'état** (les groupes C et D portent un bandeau d'avertissement).

## Structure des dossiers

```
TIPE/
├── ETAT.md                    OÙ ON EN EST : état, calendrier recalé, prochaines actions
├── JOURNAL.md                 Historique daté (matière du DOT)
├── audit/                     Audit complet du 02/12/2026
├── fiches/                    Fiches de route par étape (2 pages A4, HTML + PDF)
├── oral/                      Présentation du projet du 18/11/2026 : PDF, texte dit
├── presentation-projet.html   Présentation du projet aux professeurs (8 min)
├── index.html                 Page d'accueil (liens présentations + PDF + docs)
├── pre-soutenance.html        Pré-soutenance ~5 min (v2 ; la v1 a été présentée en juin 2026)
├── presentation-finale.html   Présentation finale (oral 15 min + 15 min) + annexes (v2)
├── *.pdf                      PDF vectoriels (sombre) + *-clair.pdf (impression)
├── favicon.svg
├── css/
│   ├── blueprint.css          Thème « Blueprint » (sombre)
│   └── blueprint-light.css    Surcharge palette claire (impression)
├── libs/                      reveal.js, MathJax (SVG), polices — pour le hors-ligne
├── assets/                    Photos de l'enceinte, schémas, courbes de mesure
├── analyse/                   Code Python d'analyse (lecture des mesures →
│                              identification Thiele-Small → optimisation sur
│                              séries E12 → figures) : environ 20 000 lignes dont
│                              4 500 de tests, 187 tests au vert (02/12/2026) ;
│                              voir analyse/LISEZMOI.md
├── protocole/                 Livret de manipulations (PROTOCOLE-EXPERIENCES.html
│                              et son PDF A4 à imprimer, relus le 23/09/2026)
├── archive-v1/                Instantané complet du sujet v1 (gelé, autonome)
├── _gen.py                    Courbes calculées de la v1 (Bode, impédance)
├── README.md                  Ce fichier
├── CLAUDE.md                  Mémoire de projet entre sessions
├── FEUILLE-DE-ROUTE.md        Plan de travail v2 : phases, critères, calendrier
├── REFERENCE-TECHNIQUE.md     Compagnon « comment et pourquoi » de
│                              FEUILLE-DE-ROUTE.md : modèles et démonstrations,
│                              montages de mesure, incertitudes, cadre SCEI, sources
├── DECISIONS-PHASE-0.md       Décisions de la phase 0 une fois gelées (critères
│                              chiffrés, niveaux d'écoute de référence, conventions)
├── PARCOURS.md                Liste ordonnée des actions de Thomas, de A à Z
├── MCOT.md                    Brouillon de la fiche MCOT (v2)
├── EXPORT-PDF.md              Procédure d'export PDF
├── dissertation/              « Un bon sujet de TIPE ? » : dissertation pour / contre
│                              (HTML + PDF A4 de 4 pages, 30/09/2026)
├── _alleger_pdf.py            Allègement sans perte des PDF exportés (plafond SCEI)
├── NOTES-TIPE.md              Questions probables du jury + réponses préparées (v2)
├── .claude/
│   ├── memoire/               Mémoire de travail de Claude, versionnée (index MEMORY.md,
│   │                          importé par CLAUDE.md) : elle suit le projet d'un compte à l'autre
│   └── launch.json            Serveur de prévisualisation (python -m http.server 8123)
└── .gitattributes             Fins de ligne : LF imposé aux sources Python
```

## Reprendre le projet sur un autre compte Claude

Le dépôt GitHub est la **seule source de vérité**. Tout ce qui sert au projet
y est, y compris la mémoire de travail de Claude (`.claude/memoire/`), que
`CLAUDE.md` charge à chaque session : un autre compte Claude n'a besoin de rien
d'autre que ce dépôt.

**Une seule fois, sur le nouveau compte**

1. **Accès au dépôt.** Il appartient au compte GitHub `thomasMareel` et il est
   public : tout le monde peut le lire, seul ce compte GitHub peut y écrire.
   - *Claude Code sur ordinateur* (application de bureau ou terminal) : cloner
     le dépôt (étape 2), puis ouvrir le dossier `tipe-filtrage-enceinte` comme
     dossier de travail. Pour pouvoir pousser, Git doit être connecté au compte
     GitHub `thomasMareel` sur cette machine (sous Windows, le premier
     `git push` ouvre la connexion dans le navigateur).
   - *Claude Code sur le web* (claude.ai/code) : connecter le compte GitHub
     `thomasMareel` au compte Claude, autoriser l'application GitHub de Claude
     sur le dépôt `tipe-filtrage-enceinte`, puis le choisir pour la session.
   - Si l'autre compte Claude est relié à **un autre compte GitHub**, ajouter
     celui-ci comme collaborateur du dépôt (GitHub → Settings → Collaborators).
2. **Cloner** (ordinateur seulement) :
   ```bash
   git clone https://github.com/thomasMareel/tipe-filtrage-enceinte.git
   ```
3. **Installer les dépendances Python** (Python 3.10 ou plus récent) :
   ```bash
   python -m pip install -r analyse/requirements.txt
   ```
   L'export PDF demande en plus `pikepdf` (et `pypdf`), Chrome et Node pour
   decktape : voir `EXPORT-PDF.md`.
4. **Vérifier** : la commande suivante doit annoncer 171 tests et `OK`.
   ```bash
   python -m unittest discover -s analyse/tests
   ```

**À chaque session, quel que soit le compte**

- **Au début** : demander à Claude de récupérer le travail de l'autre compte
  (`git pull`). Il le sait aussi : c'est écrit en tête de `CLAUDE.md`.
- **À la fin** : demander à Claude de **commiter et pousser** sur `main`. Ce qui
  n'est pas poussé n'existe pas pour l'autre compte.
- **Un seul compte à la fois.** Si les deux ont travaillé en parallèle, demander
  à Claude de fusionner les deux versions, jamais d'en écraser une.
- Ce que Claude doit retenir d'une session à l'autre s'écrit dans
  `.claude/memoire/`, pas dans la mémoire propre au compte.

Reste propre à chaque machine, et n'est pas versionné : `.claude/settings.local.json`
(permissions accordées à Claude sur ce poste), `.claude/worktrees/` (copies de
travail temporaires de l'application), `analyse/resultats/` (régénérable par
`python analyse/tout_refaire.py`) et `_pdfbuild/`.

## Lancer la présentation

reveal.js, MathJax et les polices sont hébergés localement dans `libs/` :
**aucune installation ni connexion** n'est nécessaire. Il faut juste servir le
dossier via un petit serveur local (MathJax et le mode print-pdf fonctionnent
mal en `file://`).

Avec Python (déjà présent sur la plupart des machines) :

```powershell
# depuis le dossier du projet
python -m http.server 8123
```

Puis ouvrir <http://localhost:8123> dans un navigateur (Chrome recommandé).

- Navigation : flèches, `Espace` (suivant), `Échap` (vue d'ensemble).
- Notes du présentateur : touche `S` (ouvre la vue présentateur).

## Export PDF

Export par **decktape** au gabarit 1024 × 768, sur l'URL `…/presentation-finale.html?export`
(le paramètre retire le fond quadrillé), puis **allègement sans perte** :

```powershell
python _alleger_pdf.py presentation-finale.pdf presentation-finale-clair.pdf pre-soutenance.pdf pre-soutenance-clair.pdf
```

Sans cette seconde étape, la présentation finale dépasse le plafond SCEI de 5 Mo.
Procédure détaillée, variante claire et contrôles dans `EXPORT-PDF.md`.
