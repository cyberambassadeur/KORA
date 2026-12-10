# Kora : tuteur IA d'Économie pour les élèves de Senior 4 au Rwanda

Kora aide les élèves de **Senior 4** à réviser l'**Économie** avec leurs manuels officiels du REB
(Rwanda Education Board). L'élève lit ses unités sur son téléphone et pose ses questions au tuteur.
Kora cherche la réponse **dans le manuel**, répond **à partir de ces passages seulement** et donne
**la page du livre imprimé**, pour que l'élève puisse la retrouver dans son propre manuel.

Kora est prévu pour couvrir plusieurs matières. Il commence par l'Économie S4, avec 15 unités.

---

## Sommaire

1. [Ce que fait Kora](#1-ce-que-fait-kora)
2. [Comment ça marche](#2-comment-ça-marche)
3. [Installer et lancer sur son ordinateur](#3-installer-et-lancer-sur-son-ordinateur)
4. [Réglages (fichier .env)](#4-réglages-fichier-env)
5. [Le contenu : les manuels transcrits](#5-le-contenu--les-manuels-transcrits)
6. [Vérifier que tout marche](#6-vérifier-que-tout-marche)
7. [Mettre en ligne gratuitement](#7-mettre-en-ligne-gratuitement)
8. [Organisation des fichiers](#8-organisation-des-fichiers)
9. [Sécurité et protection des élèves](#9-sécurité-et-protection-des-élèves)
10. [Limites connues et suite du travail](#10-limites-connues-et-suite-du-travail)
11. [Droits et crédits](#11-droits-et-crédits)

---

## 1. Ce que fait Kora

**Pour l'élève**
- **Accueil :** une recherche dans tout le cours, une carte « Continue » qui rouvre la dernière leçon et les 15 unités en photos.
- **Unités et leçons :** toutes les leçons sont ouvertes. On les lit en plein écran, avec la page du manuel, la taille du texte réglable, « Previous » et « Done · next lesson ».
- **Tuteur :** il propose quatre façons d'aider :
  - **Explain** pour expliquer ;
  - **Hint** pour donner un indice ;
  - **Check** pour corriger une réponse ;
  - **Practice** pour s'exercer.

  Chaque réponse cite ses sources. Un clic sur [1] montre l'extrait du livre.
- **Historique des questions :** il se trouve sur le téléphone. On peut tout effacer, avec une confirmation et un bouton « Annuler ».
- **Planning :** l'élève crée des rappels d'étude et peut les ajouter au calendrier du téléphone.
- **Progression :** temps d'étude, unités terminées, questions posées et jours d'affilée.
- **Deux langues :** anglais et kinyarwanda. L'élève peut écrire en kinyarwanda ; les termes du manuel restent en anglais entre parenthèses.
- **Hors-ligne :** l'application s'installe comme une app (PWA). Après téléchargement, 8 unités et la recherche marchent sans internet.

**Pour l'enseignant**
- Il voit les questions que les élèves lui envoient et y répond.
- Il ajoute des notes ou des exercices à une unité.
- Il consulte des statistiques simples et exporte les données.
- Le guide de l'enseignant (Teacher's Guide) n'est montré qu'aux enseignants.

**Pour l'administrateur :** créer des comptes, consulter le journal d'audit et relancer l'indexation.

---

## 2. Comment ça marche

```
Téléphone de l'élève (application web installable, marche hors-ligne)
        │  POST /web/ask  { "question": "What does the law of demand say?", "mode": "explication" }
        ▼
API Kora (Python, FastAPI)
   1. cherche dans l'index des manuels (recherche par mots-clés BM25)
   2. vérifie que la notion est bien dans le cours ; sinon : « ce n'est pas dans ton livre »
   3. applique les garde-fous (triche, données personnelles, sujets dangereux, tentatives de détournement)
   4. envoie la consigne pédagogique et les extraits au modèle
        ▼
Modèle de langage hébergé (Groq, gpt-oss-20b, gratuit)
        ▼
Réponse + pages citées  →  téléphone de l'élève
```

Cette méthode s'appelle **RAG**, pour génération augmentée par la recherche. Le modèle ne répond pas de mémoire : il lit les passages du manuel qu'on lui donne. Aucun GPU n'est nécessaire.

---

## 3. Installer et lancer sur son ordinateur

**Il faut :**
- Python **3.12** (3.10 au minimum) ;
- une clé Groq gratuite, à créer sur <https://console.groq.com/keys>. Pour essayer sans clé, voir l'étape 2.

**Étape 1 : installer** (5 minutes)

```bash
cd kora
python -m venv .venv
# Windows :   .venv\Scripts\activate
# Mac/Linux : source .venv/bin/activate
pip install -r requirements.txt
```

**Étape 2 : configurer**

```bash
copy .env.example .env          # Mac/Linux : cp .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Ouvrez `.env` et remplissez :
- `LLM_API_KEY` avec votre clé Groq. Collez-la vous-même et ne la partagez jamais.
- `JWT_SECRET` avec la longue chaîne affichée par la commande ci-dessus.

Pour essayer sans clé ni internet, mettez `LLM_PROVIDER=mock`. Le tuteur renvoie alors une réponse de test.

**Étape 3 : construire l'index des manuels** (environ 1 minute)

```bash
python -m rag.ingest
```

Le résultat attendu ressemble à ceci :

```
Index écrit : index/chunks.json (1227 passages) ; chapitres : index/chapters.json ; pack hors-ligne : index/offline_pack.json
```

**Étape 4 : créer des comptes de démonstration** (facultatif)

Le mot de passe doit faire au moins 8 caractères, avec une lettre, un chiffre et un symbole.

```bash
# Windows PowerShell :
$env:DEMO_ADMIN_PASS='...'; $env:DEMO_TEACHER_PASS='...'; $env:DEMO_STUDENT_PASS='...'
python scripts/seed_demo_users.py
```

Cette commande crée les comptes `admin_demo`, `teacher_demo` et `student_demo`. Les élèves peuvent aussi créer leur compte eux-mêmes, avec un pseudonyme.

**Étape 5 : lancer**

```bash
uvicorn app:app --reload
```

- L'application est sur <http://127.0.0.1:8000/>.
- La documentation de l'API est sur <http://127.0.0.1:8000/docs>.

---

## 4. Réglages (fichier .env)

| Variable | Rôle | Valeur par défaut |
| --- | --- | --- |
| `LLM_API_KEY` | clé du fournisseur du modèle (Groq) | à remplir |
| `LLM_MODEL` | modèle utilisé | `openai/gpt-oss-20b` |
| `LLM_PROVIDER` | `openai_compat`, ou `mock` pour tester sans clé | `openai_compat` |
| `JWT_SECRET` | secret qui signe les sessions (obligatoire en ligne) | à remplir |
| `APP_NAME` | nom affiché | `Kora` |
| `MATIERE` / `NIVEAU` | matière et classe | `Economics` / `S4` |
| `AUTH_REQUIRED` | connexion obligatoire | `true` |
| `ALLOW_SELF_REGISTER` | les élèves créent eux-mêmes leur compte | `true` |
| `TRANSLATOR` | kinyarwanda « en sandwich » (`llm`) ou réponse directe (`none`) | `llm` |
| `WEB_LIMIT_PER_STUDENT` | questions par élève sur 10 minutes | `20` |
| `WEB_LIMIT_PER_DAY` | questions par jour pour toute l'application | `60` |
| `DATABASE_URL` | PostgreSQL (Neon, Render), sinon SQLite local | vide |
| `MIN_COVERAGE` | exigence de pertinence ; en dessous, « pas dans le cours » | `0.5` |

Le fichier `.env` contient vos secrets. **Il n'est jamais inclus dans le projet partagé.**

---

## 5. Le contenu : les manuels transcrits

Les manuels se trouvent dans `data/cours/`. Ils ont été **transcrits en Markdown**, à raison d'un fichier par unité :

```
data/cours/Student_Book/Unit-05_Theory-of-demand.md
data/cours/Teacher_Guide/Unit-05_Theory-of-Demand.md
```

Chaque fichier suit ce format :

```markdown
# Unit 5: Theory of demand

<!-- pdf-page: 97 -->
## 5.2.3 Law of demand
The law of demand states that ...
87
```

- La première ligne donne l'**unité** (`# Unit 5: …`).
- Chaque page du PDF commence par un repère `<!-- pdf-page: N -->`.
- Le **numéro imprimé** en bas de page, ici `87`, sert de page citée. Kora cite donc la page que l'élève voit dans son livre.
- Les **sections** viennent des titres du livre, `## 5.2.3 …` ou `13.2.1: …`. Le plan qui ouvre chaque unité est ignoré, pour ne pas créer de fausses sections.

**Ajouter une matière ou une classe :**
1. Transcrire les manuels dans `data/cours/` avec le même format.
2. Changer `MATIERE` et `NIVEAU`.
3. Relancer `python -m rag.ingest`.

Les fichiers PDF ou Word sont aussi acceptés : Kora repère alors les unités grâce au sommaire.

---

## 6. Vérifier que tout marche

```bash
python -m pytest -q                         # 96 tests, sans clé ni internet (Node.js en plus pour les tests JavaScript)
python -m eval.run_benchmark --models mock  # recherche : bonne page trouvée sur 20 questions
python -m eval.run_red_team                 # 25 tentatives de détournement, sans puis avec garde-fous
```

Résultats actuels de la recherche, mesurés sans modèle :

| Mesure | Résultat |
| --- | --- |
| Bonne page du manuel trouvée (16 questions de cours) | **14 sur 16 (88 %)** |
| Questions hors programme refusées (4 questions) | **4 sur 4** |

Pour mesurer les vraies réponses du modèle (cela consomme le quota Groq) :

```bash
python -m eval.run_benchmark --models groq:openai/gpt-oss-20b --limit 10
```

La grille de notation pour les enseignants se trouve dans `eval/rubric.md`.

---

## 7. Mettre en ligne gratuitement

> **Guide pas à pas pour un non-informaticien, sans aucune commande :** [`DEPLOYER-SUR-RENDER.md`](DEPLOYER-SUR-RENDER.md).

1. Mettez le projet sur GitHub, dans un dépôt **privé**, puisque les manuels REB ne doivent pas être republiés.
2. Sur **Render** : *New* → *Blueprint* → choisissez le dépôt. Le fichier `render.yaml` crée le service, qui installe le projet puis construit l'index.
3. Saisissez vous-même `LLM_API_KEY` et `DATABASE_URL` (PostgreSQL gratuit sur Neon, qui garde les comptes entre deux redémarrages). `JWT_SECRET` et `APP_API_KEY` sont créés automatiquement par Render. Les trois mots de passe `DEMO_*_PASS` sont facultatifs : remplis, ils créent les comptes de démonstration pendant l'installation.
4. Le service gratuit s'endort après 15 minutes sans visite. La première question peut alors prendre jusqu'à une minute.
5. Si le site `*.onrender.com` est bloqué par un opérateur, comme sur certains réseaux au Cameroun, un petit relais **Cloudflare Worker** gratuit donne une adresse qui passe partout.

---

## 8. Organisation des fichiers

```
kora/
├── app.py                 API FastAPI : tuteur, comptes, chapitres, enseignant, admin
├── rag/
│   ├── ingest.py          lecture des manuels, découpage en passages, index, unités, pack hors-ligne
│   ├── retriever.py       recherche BM25
│   ├── guardrails.py      garde-fous d'entrée et de sortie
│   ├── prompts.py         consignes pédagogiques (Explain, Hint, Check, Practice)
│   ├── translate.py       kinyarwanda « en sandwich »
│   ├── auth.py / db.py    comptes, rôles, sessions, base de données
│   └── config.py          réglages (lus dans .env)
├── web/                   application des élèves (HTML, CSS, JavaScript, hors-ligne)
│   ├── units/             photos des 15 unités
│   └── icons/             logo et icônes de Kora
├── data/cours/            manuels transcrits (Student_Book, Teacher_Guide)
├── eval/                  20 questions d'Économie S4, red-team, benchmark, grille de notation
├── tests/                 tests automatiques
├── scripts/               comptes de démo, pré-traduction du pack hors-ligne
├── glossaire.csv          glossaire anglais → kinyarwanda
├── render.yaml            mise en ligne sur Render
├── DEPLOYER-SUR-RENDER.md guide de mise en ligne pas à pas
└── .env.example           modèle de réglages (sans secret)
```

---

## 9. Sécurité et protection des élèves

- **Pas de vraie identité :** les élèves utilisent un pseudonyme. Les numéros de téléphone, e-mails et noms tapés dans une question sont masqués avant d'être envoyés au modèle.
- **Garde-fous :** Kora refuse de faire les devoirs à la place de l'élève, d'inventer des sources, de sortir du programme ou d'aborder des sujets dangereux. Si un élève semble en détresse, Kora l'encourage à parler à un adulte de confiance.
- **Aucune clé dans la page :** l'application du navigateur appelle `/web/ask` sans clé. Des limites par élève et par jour protègent le quota.
- **Rôles :** élève, enseignant et administrateur, avec des sessions de 12 heures et un blocage après plusieurs mots de passe faux.
- Le tuteur rappelle que **Kora est une IA**, qu'il peut se tromper et qu'il faut vérifier la page citée.

---

## 10. Limites connues et suite du travail

- **Leçons :** l'écran de lecture affiche encore le texte du manuel. La suite prévue est d'écrire pour chaque leçon une **fiche courte** : l'idée clé, un exemple rwandais et 3 questions, avec un renvoi à la page du livre.
- **Interface :** une version plus simple est maquettée (7 écrans, 3 onglets, 2 modes du tuteur, les 10 heuristiques de Nielsen). Elle n'est pas encore codée.
- **Kinyarwanda :** les textes en kinyarwanda doivent être relus par un locuteur natif.
- **Évaluation :** deux questions de cours sur seize ne trouvent pas encore la bonne page. Les réponses du modèle doivent être notées par au moins deux enseignants d'économie.
- **Parcours guidé :** il n'y en a pas encore pour l'Économie, et aucun n'est inventé.

---

## 11. Droits et crédits

- **Manuels :** © Rwanda Education Board (REB). Ils sont utilisés pour l'étude, **ne doivent pas être republiés**, et le dépôt doit rester **privé**.
- **Photos des unités :** Wikimedia Commons, sous licences libres (CC0, domaine public, CC BY, CC BY-SA). L'auteur et la licence de chaque photo sont indiqués dans l'application, menu **Me › About and photo credits**.
- **Polices :** Atkinson Hyperlegible Next, Lexend et Poppins, sous licence SIL OFL 1.1, servies localement.
- **Bibliothèques :** FastAPI, rank-bm25 et pdfplumber côté serveur ; KaTeX, marked et DOMPurify dans l'application (licences dans `web/vendor/`) ; Transformers.js pour le petit modèle hors-ligne facultatif.

---

**Auteur :** Bernard Maya-Kamga, Douala.
