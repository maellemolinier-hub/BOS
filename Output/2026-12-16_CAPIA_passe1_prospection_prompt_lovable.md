# Passe 1 — Prospection restaurateurs (prompt Lovable, construit par Claude)

Statut : **prêt, pas encore envoyé**. En attente du go de Maëlle sur l'estimation.
Estimation : **6 à 12 crédits** (comparables : 6,9 / 7 / 7,7 / 10,3). Arrêt et retour à Maëlle si > 12.

---

Objectif : rendre la prospection entrante et sortante utilisable par la propriétaire (Maëlle) pour la cible restaurateurs. **Aucun envoi, aucune publication, aucun appel IA, aucune écriture HubSpot dans cette passe.** Ne touche à aucun fichier lié à Plume, TEST-COM-01, fixtures, team-plume-brief, assistant-drafts, test-4b, ni aux migrations existantes.

## 1. Base de données (migration additive 0016, rien de modifié dans l'existant)
- `inbound_form_targets` (organization_id uuid PK → organizations, enabled boolean default false, created_by uuid, created_at). RLS : select/insert/update réservés à `has_org_role(organization_id, ['owner'])`. Pas de delete.
- `inbound_requests` (id, organization_id, restaurant_name text 2–120, city text 2–80, contact_name text 2–80, email text ≤ 160 nullable, phone text ≤ 30 nullable, google_maps_url text ≤ 500 nullable, message text ≤ 1000 nullable, consent boolean NOT NULL check true, status text default 'nouveau' check in ('nouveau','en_cours','repondu','clos'), created_at). Au moins email OU téléphone requis (check). RLS : select/update pour membres owner/admin de l'organisation ; **aucun insert direct** (ni anon ni authenticated) ; pas de delete.
- Fonction `submit_inbound_request(...)` SECURITY DEFINER, `search_path = public`, EXECUTE accordé à `anon` et `authenticated` uniquement : valide les longueurs, refuse si aucune cible `enabled = true`, insère pour la seule organisation cible activée ; limites : 3 demandes / 24 h pour un même email ou téléphone, 50 demandes / 24 h au total ; retourne seulement 'ok' / 'limite' / 'ferme' (jamais d'id ni de données).
- `prospects` (id, organization_id, restaurant_name 2–120, city 2–80, source_url ≤ 500 nullable, constat text ≤ 500, priority smallint 1–3 default 2, status text default 'a_contacter' check in ('a_contacter','contacte','repondu','pas_interesse','ne_plus_contacter'), contacted_at timestamptz nullable, relance_done boolean default false, created_by uuid, created_at). RLS : membres de l'organisation (même modèle que `contacts`), delete owner/admin.
- Aucune clé `service_role` côté navigateur ; aucun `supabaseAdmin` dans ce lot.

## 1 bis. Rôles et journal (correction de Maëlle)
- **CAPIA = l'assistante de prospection** (entrante ET sortante). **BOSS = reçoit et distribue.** Ne pas confondre avec le parcours Communication (BOSS → Lila → Plume → Sentinelle) : ne pas le modifier.
- Chaque demande entrante et chaque prospect sortant ajouté est **attribué par BOSS à CAPIA** : écrire dans `action_logs` une ligne `action = 'boss.assigned'`, `details = {agent: 'CAPIA', role: 'prospection', kind: 'entrant'|'sortant', ref: <id>, method: 'regle_de_coordination_sans_ia'}`. Pour l'entrant, c'est `submit_inbound_request` qui l'écrit (actor_id null). Pour le sortant, le client de la session l'écrit (actor_id = auth.uid()).
- Quand le brouillon est affiché pour la première fois : ligne distincte `action = 'capia.draft_prepared'`, `details = {ref, mode: 'modele_local_sans_ia'}`. Quand Maëlle copie : `capia.copied_by_owner` ; quand elle marque contacté/répondu : `capia.status_changed`. Jamais de ligne « envoyé ».
- Dans chaque fiche, afficher : « Attribué par BOSS → CAPIA (prospection) · règle de coordination, sans IA » puis « Brouillon préparé par CAPIA · modèle local, sans IA ».
- Note : la fiche V1.1 16-CAPIA dit « accueil » et confie la prospection sortante à Écho ; la décision de Maëlle du 16/12 fait de CAPIA l'assistante de prospection. Ne pas modifier les fiches V1.1 dans cette passe.

## 2. Page publique `/diagnostic` (hors `_authenticated`)
- Titre : « Restaurateurs : votre diagnostic de visibilité Google offert ». Sous-titre : « Recevez 3 points concrets pour être mieux trouvé sur Google et Google Maps. Gratuit, sans engagement. »
- Champs : nom du restaurant*, ville*, votre nom*, email, téléphone (au moins un des deux), lien Google Maps (facultatif), message (facultatif), case obligatoire « J'accepte d'être recontacté(e) au sujet de ce diagnostic. Mes données ne sont utilisées que pour cela. »
- Champ piège caché (honeypot) : si rempli, afficher le succès sans rien enregistrer.
- Appelle `submit_inbound_request` via le client public. Messages : ok → « Merci ! Vous recevrez votre diagnostic sous 48 h ouvrées. » ; limite → « Demande déjà reçue, merci. » ; ferme → « Le formulaire est momentanément fermé. »
- Aucun prix sur la page. Pas de lien vers d'autres offres. Style cohérent avec la page d'accueil (bleu nuit / doré).

## 3. Écran privé `/app/prospection` (ajouté dans le menu, libellé « Prospection »)
Bandeau permanent : « Rien n'est envoyé automatiquement. Vous copiez et envoyez vous-même chaque message. »

Onglet **Entrants** :
- Interrupteur « Formulaire public ouvert / fermé » (owner seulement, écrit `inbound_form_targets`), avec le lien `/diagnostic` à copier.
- Liste des demandes (plus récentes d'abord) : restaurant, ville, contact, date, statut.
- Ouvrir une demande → brouillon de réponse **généré localement par modèle (sans IA)**, étiqueté « Brouillon CAPIA (prospection) — à valider, non envoyé » :
  « Bonjour [contact_name], Merci pour votre demande. J'ai regardé [restaurant_name] sur Google et Google Maps. Voici vos 3 points prioritaires : 1. … 2. … 3. … Vous pouvez tout faire vous-même. Si vous préférez que je m'en occupe, je vous propose un appel de 15 minutes. Maëlle »
  Les 3 points sont des zones de texte que Maëlle remplit. Boutons : « Copier le texte », « Marquer comme répondu ». Aucun bouton d'envoi.

Onglet **Sortants** :
- Formulaire « Ajouter un restaurant » : nom, ville, lien source, constat précis (obligatoire, 10–500 car.), priorité 1–3 (1 = à contacter en premier).
- Tableau trié par priorité puis date : restaurant, ville, constat, priorité, statut.
- Pour chaque ligne, message **pré-rempli localement (sans IA)**, étiqueté « Brouillon CAPIA (prospection) — à valider, non envoyé » :
  « Bonjour, En cherchant un restaurant à [city] sur Google, je suis tombée sur [restaurant_name]. J'ai remarqué que [constat]. C'est rapide à corriger et ça joue directement sur le nombre de clients qui vous trouvent. Si ça vous intéresse, je peux vous envoyer gratuitement un petit diagnostic de votre visibilité Google (3 points à améliorer). Aucun engagement. Bonne journée, Maëlle — Cap Entreprendre »
- Boutons : « Copier le message », « Marquer comme contacté » (enregistre la date), statut modifiable.
- Règles affichées et appliquées : relance possible seulement 7 jours après `contacted_at`, une seule fois (bouton « Copier la relance » visible seulement dans ce cas, puis `relance_done = true`) ; statuts « pas intéressé » et « ne plus contacter » masquent tous les boutons de copie.
- Compteur en haut : à contacter / contactés / réponses.

## 4. Sentinelle (contrôle local, sans IA)
Avant chaque « Copier », vérifier le texte : refuser s'il contient un prix (€, euros, chiffres suivis de €), un lien autre que celui saisi par Maëlle, ou des crochets non remplis ; afficher le motif.

## 5. Tests (vitest), en plus des existants qui doivent rester verts
- migration : RLS activée sur les 3 tables ; aucun GRANT INSERT direct sur `inbound_requests` ; fonction SECURITY DEFINER avec search_path ; EXECUTE seulement anon/authenticated.
- `/diagnostic` : consentement obligatoire ; email ou téléphone obligatoire ; honeypot n'appelle pas la fonction.
- modèles de messages : aucun prix, aucun lien, prénom/ville/constat bien insérés.
- Sentinelle locale : refuse « 990 € », « 1 000 € », un lien inconnu, « [constat] » non rempli.
- relance : invisible avant 7 jours, invisible après `relance_done`.
- journal : un ajout sortant produit `boss.assigned` (agent CAPIA, kind sortant) puis `capia.draft_prepared` ; la fonction entrante écrit `boss.assigned` (kind entrant) ; aucune action contenant « sent » ou « envoy ».
- réception interne fictive : un test soumet une demande fictive (« Restaurant Test Fictif », ville « Testville ») et vérifie statut 'nouveau', attribution CAPIA, brouillon sans prix.
- aucun appel `fetch` vers un service d'envoi, aucun import de `client.server`, `supabaseAdmin`, `assistant-drafts`, `team-plume-*` dans les nouveaux fichiers.
- suite complète verte (452 tests actuels + nouveaux).

## 6. À la fin
Donne : commit, fichiers modifiés, migration appliquée ou non, nombre de tests, et confirme qu'aucune publication n'a eu lieu.
