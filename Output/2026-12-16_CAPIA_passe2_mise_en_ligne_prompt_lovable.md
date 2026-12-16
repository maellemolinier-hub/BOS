# Passe 2 — Préparer la mise en ligne (prompt Lovable, construit par Claude)

Statut : **prêt, non envoyé**. À lancer après la fin et la relecture de la passe 1, sur go de Maëlle.
Estimation : **8 à 15 crédits**. Arrêt et retour à Maëlle si > 15.
La publication elle-même reste un **go séparé** de Maëlle, après cette passe.

---

Objectif : rendre CAPIA 360° publiable pour l'usage réel de la propriétaire (Maëlle), sans rien d'affiché comme réel qui ne l'est pas, et sans que des inconnus puissent créer un compte. **Aucun envoi, aucune publication, aucune écriture HubSpot.** Ne touche pas à TEST-COM-01, aux fixtures, à team-plume-brief, à test-4b ni aux migrations existantes.

## 1. Inscriptions fermées
- Désactiver l'inscription publique : retirer le formulaire d'inscription de `/auth` (connexion seule) et désactiver les nouvelles inscriptions dans la configuration d'authentification du backend Lovable Cloud de ce projet. Le compte existant de la propriétaire reste fonctionnel.
- Page d'accueil `/` : retirer « Créer mon espace » et « Essayer une commande fictive » ; garder « Se connecter ». Ajouter un lien discret « Demander un diagnostic gratuit » vers `/diagnostic`.
- Test : `/auth` ne contient plus `signUp`.

## 2. Plus aucune donnée fictive présentée comme réelle
- Écrans Agenda, Alertes, Appels, Devis, Emails, et le bloc d'alertes de l'accueil `/app` : en mode normal, ne plus importer `DEMO_*` ; afficher un état vide honnête « Pas encore connecté — rien de réel ici pour l'instant » avec le badge « Non connecté ». Les données de démonstration restent uniquement dans les tests et fixtures existants.
- Tests : ces routes n'importent plus `DEMO_EVENTS`, `DEMO_AUTOMATIONS`, `DEMO_CALLS`, `DEMO_DOCS`, `DEMO_EMAILS`, `DEMO_ALERTS`.

## 3. Tarifs à jour dans les brouillons IA quotidiens (`assistant-drafts.server.ts` → `SAFETY_RULES`)
- Remplacer la phrase des offres par : « Offres en vigueur : site internet simple à partir de 1 000 € (500 € à la commande, 500 € à la livraison) ; site avec boutique à partir de 1 490 € (745 € à la commande, 745 € à la livraison) ; assistance obligatoire 99 €/mois pendant 12 mois ; nom de domaine offert la première année. CAPIA Resto (restaurants, assistante vocale) : 1 900 € à la commande + 199 €/mois d'assistance obligatoire. Aucune autre offre, aucune remise. Par défaut, n'écris aucun prix : apporte d'abord un conseil utile. »
- Tests : `SAFETY_RULES` ne contient ni « 990 » ni « 59 € » ; contient « 1 000 € » et « 99 €/mois ».
- Vérifier (lecture seule) que les migrations 0011 à 0014 sont appliquées sur le backend de ce projet et le dire dans le compte rendu.

## 4. Prospection : deux personas (décision de Maëlle)
- Table `prospects` : ajouter `segment text not null default 'restaurant' check in ('restaurant','sans_site')` et `metier text` (≤ 80) (migration additive 0017).
- Formulaire « Ajouter un prospect » : choix du segment.
  - **Restaurateur → CAPIA vocal.** Modèle local (sans IA) : « Bonjour, En plein service, difficile de décrocher à chaque appel, et un appel manqué, c'est souvent une réservation ou une commande perdue. [constat] CAPIA est une assistante vocale qui répond au téléphone de [restaurant_name] quand vous ne pouvez pas, et vous transmet chaque demande. Vous pouvez l'écouter sur la démo : https://capia-resto-demo.lovable.app. Si ça vous intéresse, je vous propose un essai de 15 minutes, sans engagement. Bonne journée, Maëlle — Cap Entreprendre »
  - **Autre métier sans site → site internet.** Modèle local (sans IA) : « Bonjour, En cherchant [metier] à [city] sur Google, je suis tombée sur [restaurant_name]. Je n'ai pas trouvé de site internet pour votre activité : aujourd'hui, beaucoup de clients comparent en ligne avant d'appeler. Si ça vous intéresse, je peux vous envoyer gratuitement 3 conseils pour être mieux trouvé sur Google, même sans site. Aucun engagement. Bonne journée, Maëlle — Cap Entreprendre »
- Libellé du champ « restaurant » → « Entreprise ». Sentinelle locale : autoriser uniquement le lien de démo ci-dessus en plus du lien saisi ; prix toujours refusés.
- Filtres en haut du tableau : Tous / Restaurateurs (vocal) / Sans site.
- Import CSV (bouton « Importer une liste ») : colonnes `entreprise,metier,ville,adresse,lien_google_maps,constat,segment` ; aperçu avant import ; doublons (même entreprise + ville) ignorés ; chaque ligne importée écrit `boss.assigned` (CAPIA, sortant).
- `/diagnostic` : remplacer « Restaurateurs : » par « Commerçants, artisans, restaurateurs : » et ajouter un champ « Votre métier » (obligatoire, ≤ 80) transmis à `submit_inbound_request` (paramètre optionnel ajouté, rétrocompatible).

## 5. Tests
- Suite complète verte (existants + nouveaux), build OK.
- Aucun nouveau fichier n'importe `client.server`, `supabaseAdmin` ni un service d'envoi.

## 6. À la fin
Donne : commit, fichiers modifiés, migrations appliquées, état des migrations 0011–0014, nombre de tests, confirmation d'inscriptions fermées, et confirme qu'aucune publication n'a eu lieu.
