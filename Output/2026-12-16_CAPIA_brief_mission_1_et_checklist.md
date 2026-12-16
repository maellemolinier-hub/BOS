# CAPIA — Brief de la 1re mission réelle et liste de contrôle avant publication (16/12/2026)

## Répartition des rôles
| Qui | Rôle |
|---|---|
| **Maëlle** | Décide, valide chaque livrable, donne chaque go (coût, publication, connexion) |
| **Dot** | Construit dans Lovable et Supabase, exécute les passes validées, rapporte crédits, diff et tests |
| **Claude** | Rédige les briefs et les grilles, relit le code et les journaux en lecture seule, contrôle les preuves, tient la grille à jour |

## Brief de la mission 1 (à coller dans CAPIA, onglet Équipe)

```
Mission interne · Coordination : BOSS
Objectif : un post LinkedIn pour présenter le Pack Digitalisation au nouveau tarif.
Offre (seuls chiffres autorisés) :
- Site simple : 1 000 € (500 € à la commande, 500 € à la livraison)
- Site avec boutique : à partir de 1 490 € (745 € / 745 €)
- Assistance obligatoire : 99 €/mois pendant 12 mois
- Nom de domaine offert la 1re année
- Inclus : site, fiche Google Business, 6 mois de réseaux sociaux, assistant IA (devis, rendez-vous), 12 mois de conseils
Cible : artisans, commerçants et indépendants, 1 à 10 salariés.
Étape 1 — Lila : angle, accroche, CTA, canal LinkedIn.
Étape 2 — Plume : post de 80 à 150 mots, ton direct, sans témoignage, remise ni chiffre inventé.
Étape 3 — Sentinelle : contrôle (prix exacts, rien d'inventé, aucune publication).
Décision : Maëlle. Rien n'est publié.
```

**Réussi si :** Lila passe avant Plume · seuls les prix ci-dessus apparaissent · Sentinelle rend un verdict motivé · statut « Non publié » · le rapport indique si Plume a utilisé l'IA ou le modèle local.

## Liste de contrôle avant publication du dashboard
| # | Point | Preuve attendue | Statut |
|---|---|---|---|
| 1 | Accès réservé : sans session, Équipe et Direction renvoient vers /auth | contrôle navigateur (Dot, 16/12) | ✅ |
| 2 | Compte de Maëlle seul rattaché à son organisation | liste des membres | ⏳ |
| 3 | Aucune clé service_role ni secret dans le code | recherche (Claude, 16/12) : clé lue seulement par variable serveur dans `client.server.ts`, importé par aucun autre fichier | ✅ |
| 4 | Aucun chiffre fictif affiché par défaut (7 routes) | passe 1 + captures | ⏳ |
| 5 | Actions externes bloquées (HubSpot, e-mail, réseaux, paiement) | tests 4a/4c + 4b réel | ⏳ 4b réel partiel |
| 6 | Plume IA plafonnée, brouillon seulement, drapeau réversible | passe 2 + tests | ⏳ |
| 7 | Diagnostic oui/non retiré ou protégé | passe du 16/12 : aucun fichier touché, pas de diagnostic dans le code | ✅ |
| 8 | Tests au vert | rapport Dot (48/48 avant passes) | ⏳ à rejouer |
| 9 | Retour arrière connu (version précédente, drapeau off) | note de Dot | ⏳ |
| 10 | Estimation de publication et go explicite de Maëlle | message de Maëlle | ⏳ |
