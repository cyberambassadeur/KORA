# Mettre Kora en ligne sur Render : guide pas à pas

Ce guide s'adresse à quelqu'un qui **n'est pas informaticien**. Il suffit de suivre les étapes dans l'ordre, sans
taper de commande. À la fin, Kora a une adresse internet (par exemple `https://kora-ab12.onrender.com`) que les
élèves ouvrent sur leur téléphone.

**Ce qu'il faut :**
- un ordinateur avec internet (Windows ou Mac) et une adresse e-mail ;
- le fichier **Kora.zip** ;
- environ **1 heure** la première fois ;
- **0 franc** : tous les services utilisés ont une offre gratuite, et aucune carte bancaire n'est demandée.

**Vous allez créer 4 comptes gratuits :**

| Service | À quoi il sert |
| --- | --- |
| **GitHub** | garder le projet en ligne, en privé |
| **Groq** | le « cerveau » du tuteur (le modèle d'IA) |
| **Neon** | la base de données (comptes des élèves, questions aux enseignants) |
| **Render** | faire tourner Kora et lui donner son adresse internet |

> **Règle d'or : les clés secrètes ne se partagent jamais.** Ne les envoyez ni par WhatsApp, ni par e-mail, ni
> dans une capture d'écran. Gardez-les dans une note privée sur votre ordinateur, le temps de l'installation.

---

## Étape 1 : préparer le dossier (2 minutes)

1. Faites un **clic droit** sur `Kora.zip`, puis **« Extraire tout… »** (sur Mac : double-clic).
2. Vous obtenez un dossier **`kora`** qui contient notamment `README.md`, `app.py` et les dossiers `web`, `data`, `rag`…
3. Placez ce dossier dans un endroit simple à retrouver, par exemple dans **Documents**.

---

## Étape 2 : mettre le projet sur GitHub, en privé (15 minutes)

### 2a. Créer le compte GitHub

1. Allez sur <https://github.com> et cliquez sur **Sign up**.
2. Entrez votre e-mail, un mot de passe et un nom d'utilisateur. Confirmez avec le code reçu par e-mail.

### 2b. Installer GitHub Desktop

C'est un logiciel gratuit qui envoie le dossier sur GitHub sans taper de commande.

1. Allez sur <https://desktop.github.com>, téléchargez **GitHub Desktop** et installez-le.
2. Ouvrez-le, cliquez sur **Sign in to GitHub.com**, puis connectez-vous avec votre compte GitHub.

### 2c. Envoyer le dossier `kora`

1. Dans GitHub Desktop, ouvrez le menu **File** puis **New repository…**
2. Remplissez la fenêtre :
   - **Name :** `kora`. Ce nom doit être **exactement** celui du dossier.
   - **Local path :** cliquez sur **Choose…** et choisissez le dossier **qui contient** `kora` (par exemple *Documents*), et non le dossier `kora` lui-même.
   - Laissez le reste comme il est, puis cliquez sur **Create repository**.
3. À gauche, la liste des fichiers apparaît. En bas à gauche, dans **Summary**, écrivez `Première version`, puis cliquez sur **Commit to main**.
4. En haut, cliquez sur **Publish repository**.
5. **Important :** laissez la case **« Keep this code private »** cochée. Les manuels REB ne doivent pas être publics. Cliquez sur **Publish repository**.

Sur <https://github.com>, vous devez maintenant voir le dépôt **kora**, marqué d'un petit badge **Private**.

---

## Étape 3 : obtenir la clé Groq (5 minutes)

1. Allez sur <https://console.groq.com> et connectez-vous, par exemple avec votre compte Google.
2. Dans le menu de gauche, cliquez sur **API Keys**, puis sur **Create API Key**.
3. Donnez-lui un nom, par exemple `kora`, puis validez.
4. Une longue clé qui commence par `gsk_…` s'affiche. **Copiez-la tout de suite** et collez-la dans votre note privée : elle ne sera plus jamais affichée. Si vous la perdez, il suffit d'en créer une nouvelle.

---

## Étape 4 : créer la base de données Neon (5 minutes)

1. Allez sur <https://neon.tech> et créez un compte, par exemple avec Google ou GitHub.
2. Créez un projet :
   - **Project name :** `kora` ;
   - **Region :** choisissez une région en **Europe**, par exemple *Frankfurt*, la plus proche de l'Afrique ;
   - cliquez sur **Create project**.
3. Sur la page du projet, cliquez sur le bouton **Connect**.
4. Une adresse qui commence par `postgresql://…` et se termine par `sslmode=require` s'affiche. Si le mot de passe est masqué par des étoiles, cliquez sur **Show password**. **Copiez toute l'adresse** dans votre note privée : c'est la **DATABASE_URL**.

---

## Étape 5 : choisir les mots de passe des comptes de démonstration (2 minutes)

Cette étape est facultative mais conseillée. Kora peut créer trois comptes pour faire la démonstration :

| Compte | Rôle |
| --- | --- |
| `admin_demo` | administrateur |
| `teacher_demo` | enseignant |
| `student_demo` | élève |

Choisissez **trois mots de passe**. Chacun doit faire **au moins 8 caractères**, avec **une lettre, un chiffre et un symbole**, par exemple `Kigali-2026!`, mais inventez les vôtres. Notez-les dans votre note privée.

> Remplissez **les trois ou aucun**. S'il en manque un, l'installation sur Render s'arrête avec une erreur.

---

## Étape 6 : déployer sur Render (15 minutes, dont 10 d'attente)

### 6a. Créer le compte Render

1. Allez sur <https://render.com> et cliquez sur **Get Started**.
2. Choisissez **GitHub** pour vous connecter. Ainsi, Render pourra lire votre dépôt privé.

### 6b. Lancer le « Blueprint »

Le Blueprint lit le fichier `render.yaml` du projet et prépare tout seul presque tous les réglages.

1. Dans Render, cliquez sur **New +** en haut à droite, puis sur **Blueprint**.
2. Cliquez sur **Connect GitHub**, si on vous le demande, puis autorisez Render à accéder au dépôt **kora** (*Only select repositories* → `kora` → **Install**).
3. Choisissez le dépôt **kora** dans la liste, puis cliquez sur **Connect**.
4. **Blueprint Name :** écrivez `kora`.
5. Render affiche un service **kora** et une liste de réglages à remplir. Collez ce que vous avez noté :

| Réglage | Ce qu'il faut coller |
| --- | --- |
| `LLM_API_KEY` | la clé Groq (`gsk_…`) de l'étape 3 |
| `DATABASE_URL` | l'adresse Neon (`postgresql://…`) de l'étape 4 |
| `DEMO_ADMIN_PASS` | mot de passe de `admin_demo`, ou vide |
| `DEMO_TEACHER_PASS` | mot de passe de `teacher_demo`, ou vide |
| `DEMO_STUDENT_PASS` | mot de passe de `student_demo`, ou vide |

   `JWT_SECRET` et `APP_API_KEY` sont créés **automatiquement** par Render : vous n'avez rien à saisir pour eux.

6. Cliquez sur **Apply** (ou **Deploy Blueprint**).

### 6c. Attendre la fin de l'installation

1. Cliquez sur le service **kora** puis sur l'onglet **Events** (ou **Logs**). Vous voyez Render installer le projet, puis préparer les manuels. Une ligne `Index écrit : … (1227 passages)` apparaît.
2. Après 5 à 10 minutes, le statut passe au vert : **Live**.
3. En haut de la page du service, vous voyez l'adresse de Kora, par exemple `https://kora-ab12.onrender.com`. Notez-la.

---

## Étape 7 : vérifier que Kora marche (5 minutes)

1. Ouvrez l'adresse de Kora suivie de `/health`, par exemple `https://kora-ab12.onrender.com/health`. Vous devez voir une ligne qui contient `"statut":"ok"` et `"passages_indexes":1227`.
2. Ouvrez l'adresse de Kora sans rien derrière. L'écran **« Who are you? »** s'affiche.
3. Choisissez **Student**, puis **Create account**. Choisissez un **pseudonyme** (jamais votre vrai nom) et un mot de passe.
4. Ouvrez l'onglet **Tutor** et posez une question, par exemple *What does the law of demand say?* La réponse doit citer **Student's Book S4, p. 87**.
5. Si vous avez rempli l'étape 5, connectez-vous aussi avec `teacher_demo` : un onglet **Teacher** apparaît.

**Sur un téléphone :** ouvrez l'adresse dans Chrome, puis touchez le menu **⋮** et **« Ajouter à l'écran d'accueil »**. Kora s'installe comme une application.

---

## Étape 8 : si Kora ne s'ouvre pas au Cameroun (10 minutes)

Certains opérateurs bloquent les adresses `…onrender.com` (erreur `ERR_CONNECTION_RESET`). La solution est un relais gratuit chez **Cloudflare**, qui donne une autre adresse.

1. Créez un compte sur <https://dash.cloudflare.com/sign-up>.
2. Dans le menu de gauche, ouvrez **Workers & Pages**, puis cliquez sur **Create** et **Create Worker**.
3. Donnez-lui un nom, par exemple `kora`, puis cliquez sur **Deploy**.
4. Cliquez sur **Edit code**, **effacez tout** le code affiché, puis collez celui-ci. Remplacez l'adresse par **la vôtre**, sans `https://` :

   ```js
   export default {
     async fetch(request) {
       const url = new URL(request.url);
       url.hostname = "kora-ab12.onrender.com"; // ← votre adresse Render
       return fetch(new Request(url, request));
     },
   };
   ```

5. Cliquez sur **Deploy**. Votre nouvelle adresse ressemble à `https://kora.votre-nom.workers.dev`. C'est **celle-ci** qu'il faut donner aux élèves.

---

## Mettre à jour Kora plus tard

1. Remplacez ou modifiez les fichiers dans le dossier `kora` de votre ordinateur.
2. Ouvrez **GitHub Desktop**. Les fichiers modifiés apparaissent à gauche. Écrivez un **Summary** (par exemple `Correction du texte`), puis cliquez sur **Commit to main**, puis sur **Push origin**.
3. Render voit le changement et **redéploie tout seul** en 5 à 10 minutes. Les téléphones reçoivent la nouvelle version au chargement suivant.

---

## En cas de problème

| Ce que vous voyez | Ce qu'il faut faire |
| --- | --- |
| La première ouverture prend jusqu'à une minute | C'est normal. Le service gratuit s'endort après 15 minutes sans visite et se réveille à la première visite. |
| Le statut Render est rouge (**Failed**) | Ouvrez **Logs** et lisez les dernières lignes en rouge. Le plus souvent, un mot de passe de démonstration manque (remplissez les trois ou aucun) ou est trop faible (8 caractères, lettre + chiffre + symbole). Corrigez-le dans **Environment**, puis **Manual Deploy** → **Deploy latest commit**. |
| « The tutor could not answer » | La clé Groq est fausse ou désactivée. Créez-en une nouvelle (étape 3) et remplacez `LLM_API_KEY` dans **Environment**. |
| « The tutor has reached its question limit for today » | La limite du jour est atteinte. Elle protège le quota gratuit de Groq. Réessayez demain ou augmentez `WEB_LIMIT_PER_DAY` dans **Environment**. |
| Les comptes disparaissent après une mise à jour | `DATABASE_URL` est vide. Collez l'adresse Neon (étape 4) dans **Environment**. |
| `ERR_CONNECTION_RESET` sur le téléphone | Utilisez le relais Cloudflare (étape 8). |

---

## Rappels de sécurité

- Le dépôt GitHub doit rester **privé**, car il contient les manuels du REB.
- Ne partagez jamais la clé Groq, l'adresse Neon ni les mots de passe. Si une clé a été vue par quelqu'un, supprimez-la dans Groq et créez-en une nouvelle.
- Les élèves utilisent un **pseudonyme**, jamais leur vrai nom ni leur numéro de téléphone.
- Kora est une **IA** : elle peut se tromper. Les élèves vérifient toujours la page citée dans leur livre.
