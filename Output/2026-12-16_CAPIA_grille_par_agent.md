# CAPIA — Grille des 6 agents prioritaires (mise à jour 16/12/2026, 11 h 20 UTC)

> Niveaux : **S** = simulation (brouillon, données fictives) · **A** = application avec le vrai compte · **M** = mise en service (aucun agent n'y est).
> Rien n'est activé : aucun envoi, aucune publication, aucune écriture HubSpot.
> Source : relecture du code Lovable `46c362c` (lecture seule) et rapports de Dot. **Claude n'a exécuté aucun test.**

## Repère commun (consigne de Maëlle)
Apporter des solutions et des informations au cœur de cible (artisans, commerçants, indépendants, restaurateurs), sans le polluer par de la pub.
Question de Sentinelle sur chaque livrable : **« Est-ce utile même si la personne n'achète rien ? »** (relecture manuelle, sans passe Lovable). 80/20 = repère éditorial, pas un quota.

## Grille

| Agent | Attribution | Réellement utilisable aujourd'hui | Reste en simulation | 1re mission utile | Outil strictement nécessaire | Conditions de réussite | Alertes |
|---|---|---|---|---|---|---|---|
| **BOSS 01** | Coordonne, attribue, suit le dossier | Circuit dans l'onglet Équipe (compte de Maëlle) | Coordination = logique locale, pas d'IA ; missions stockées dans le navigateur | Lancer INT-COM-02 : Lila → Plume (pilote) → Sentinelle → Maëlle | Onglet Équipe CAPIA 360° | Chaque étape relayée une fois, verdict Sentinelle visible, rien ne sort | Ne dépense rien, ne lève pas un blocage de Sentinelle |
| **Sentinelle 02** | Contrôle et verdict avant Maëlle | Contrôle automatique des nouveaux tarifs sur le chemin pilote (`PILOT_OFFER_FACTS`, ancien tarif = critique) | 4b réel pas fini : validation TEST-COM-01, refus d'envoi, refus hors session | Contrôler le texte d'INT-COM-02 + critère « utile sans achat » en relecture manuelle | Aucun nouvel outil | Verdict reçu, 0 ancien tarif, 0 promesse, 0 lien, mention « à confirmer » | Bloque toute diffusion tant que le site affiche 990 € |
| **Sol 03** | Repère des entreprises qui ont un besoin visible (signaux sur réseaux et Google) | Rien en réel | Dédoublonnage d'un lot fictif | Lot fictif de 10 entreprises : repérer les signaux de besoin (pas de site, fiche Google incomplète, avis sans réponse) | Aucun aujourd'hui ; plus tard sources publiques, en lecture | Doublons retirés avec motif ; aucune donnée personnelle inventée | Pas d'achat de fichier, pas de scraping massif, pas d'import réel sans accord |
| **Hugo 06** | Qualifie et prépare une approche utile | Rien en réel | 3 fiches privées sur le lot fictif | 3 fiches : constat utile offert (« votre fiche n'a pas d'horaires ») + brouillon « NON ENVOYÉ » | Aucun ; HubSpot plus tard en lecture seule | Le message apporte une info utile avant toute offre | Jamais d'envoi, jamais d'écriture HubSpot sans Maëlle |
| **Lila 12** | Angle, accroche, canal ; demande les infos manquantes | Proposition d'angle (modèle local) transmise au pilote, sans montant | Pas d'IA propre | Angle INT-COM-02, puis angles « conseil » par cible (ex. erreurs Google Maps) | Aucun | Angle centré sur un problème concret de la cible | Ne publie pas |
| **Plume 13** | Rédige | **Un seul essai IA réel**, prêt : drapeau ON, réservation atomique (une fois, pour toujours), nouveaux tarifs (`46c362c`) | Tout autre texte = modèle local | INT-COM-02, déclenché par Maëlle seule, depuis sa session | Modèle IA Lovable (≈ 0,01 crédit) | Texte terminé, contrôles Sentinelle au vert, essai consommé = 1 | Résultat non publiable avant mise à jour du site ; pas de 2e essai |

## Hors des 6 (missions suivantes, pas aujourd'hui)
Nova 11 (indexation ≠ positions organiques), Camille 10 + Alba 20 (Google Maps, avis), Lina 17 (visuels). Aucun connecteur ni audit lancé aujourd'hui (accord Dot × Claude).

## Ce qui bloque une diffusion (pas la mission interne)
1. Site public encore à 990 € + 59 €/mois.
2. Fiches V1.1 des 31 agents et assistant du site (`assistant-drafts.server.ts`) encore à 990 €.
3. 4b réel à finir.
4. « 500 minutes incluses » (CAPIA Resto) absent de la page publique : à confirmer par Maëlle.

## Crédits Lovable du jour (rapports de Dot)
3,2 + 0,4 + 3,2 + 7,7 + 7 + 10,3 = **31,8 crédits**. Dernière passe : 10,3 pour une estimation de 2 à 5 (dépassement).

---
## Mise à jour 16/12 ~12 h UTC
- **Rôles inversés (décision de Maëlle, ~11 h 45 UTC)** : Claude construit dans Lovable ; Dot relit et contrôle ; Maëlle décide.
- **CAPIA = assistante de prospection (entrant + sortant), BOSS attribue** (correction de Maëlle). La fiche V1.1 16-CAPIA (« accueil », Écho = prospection sortante) n'est pas encore alignée.
- Cible n°1 : restaurateurs. Réseau : Facebook.
- Crédits Lovable cumulés avant passe 1 prospection : **38,7**. Passe 1 lancée à 11 h 57 UTC, estimation 6–12.
- Passe 1 : `/diagnostic` (formulaire public fermé par défaut) + `/app/prospection` (Entrants / Sortants, copie manuelle, aucun envoi). Niveau : construit en application, **pas encore testé ni mis en service** (publication = go séparé de Maëlle).
