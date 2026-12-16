# CAPIA — Ce qui marche vraiment aujourd'hui, réception CAPIA + Plume, lot suivant (16/12/2026, 11 h 30 UTC)

Lecture seule du code Lovable `46c362c`. **Claude n'a rien exécuté ; aucun essai consommé.**

## 1. Ce que l'application exécute réellement aujourd'hui (preuves dans le code)

| Fonction | Où | Réel ? | Limites |
|---|---|---|---|
| **Brouillons IA réguliers** pour 10 assistants : Plume, Lila, Lina, Orphée, Tempo, Néo, Sol, Écho, Iris, Hugo | `/app/direction` → bloc « Brouillons » (`AssistantDrafts`, `requestAssistantDraft`) | ✅ Oui : vrai modèle IA, réservé au compte de Maëlle + son organisation, enregistré en base | 20 brouillons/jour/assistant, 600 jetons max, étiquette « Brouillon à valider — non publié », aucun outil, aucun envoi |
| **Essai unique Plume pilote** (INT-COM-02) | Onglet Équipe | ✅ Prêt, 1 seule fois | Nouveaux tarifs ; contrôle Sentinelle dédié |
| **Commandes vocales du tableau de bord** | `/app/direction` → `VoiceStatusChat` | ⚠️ Partiel | Reconnaissance vocale du navigateur ; ne répond qu'à 3 questions fixes (« où en es-tu », « dernier résultat », « qu'est-ce qui bloque »). **Pas de chat libre, pas d'IA, aucune commande exécutée** |
| **Actions sensibles** (envoi, appel, paiement) | `executeApprovedAction` | ❌ Bloquées | Tous les connecteurs « non raccordé » ; journalisé « blocked » |
| **Vocal entrant (CAPIA Resto, appels)** | Hors de ce code (démo Vapi citée dans les fiches) | ❓ Non vérifiable par Claude | Aucun code Vapi dans Lovable ; à prouver par Dot (date, numéro de test, enregistrement) |
| **Agent CAPIA 16 (accueil)** | — | ❌ Pas dans les 10 assistants à brouillon | Prompt rédigé seulement |

### 🔴 Blocage trouvé pour l'usage quotidien de Plume
`assistant-drafts.server.ts` → `SAFETY_RULES` impose encore **« Site internet professionnel 990 € + 59 €/mois »** à tous les brouillons réguliers (et les fiches V1.1 aussi).
- Conséquence : un post de Plume qui cite le prix du site sortira à 990 €. (C'est cohérent avec le site public actuel, mais pas avec la décision de Maëlle.)
- **Contournement sans dépense, dès aujourd'hui :** demander des contenus **conseils** (valeur avant pub) **sans citer de prix**. C'est justement la consigne de Maëlle.
- **Correction durable :** une petite passe Lovable (remplacer une ligne de `SAFETY_RULES` + test « 990 absent »), à faire **en même temps** que la mise à jour du site public. Estimation à demander à Dot, go de Maëlle.

## 2. Checklist courte de réception CAPIA + Plume (à cocher par Maëlle, ~10 min)
1. [ ] Je me connecte, j'ouvre `/app/direction` : le bloc « Brouillons » s'affiche, compteur 0/20 pour Plume.
2. [ ] Je demande à Plume un post conseil **sans prix** (modèle ci-dessous). Un brouillon arrive, étiqueté « Brouillon à valider — non publié ».
3. [ ] Le brouillon ne contient ni lien, ni témoignage, ni promesse chiffrée, ni prix.
4. [ ] Le compteur passe à 1/20. Aucun bouton « publier » ou « envoyer ».
5. [ ] Je pose au micro « où en es-tu ? » à Plume : réponse d'état fixe (pas une conversation libre).
6. [ ] (Optionnel, une seule fois) Onglet Équipe : je lance INT-COM-02 ; Dot et Claude vérifient le verdict.
7. [ ] Rien n'est publié : je copie moi-même ce que je veux, après relecture.

**Demande type pour Plume (à copier) :**
> Rédige un post LinkedIn de 120 à 160 mots pour des artisans et commerçants : « 3 erreurs qui cachent votre commerce sur Google Maps », avec un conseil concret par erreur. Ton simple, utile même si le lecteur n'achète rien. Aucun prix, aucun lien, 2 emojis maximum. Termine par une question ouverte.

## 3. Lot suivant des agents, par dépendance

| Lot | Agents | Dépend de | Ce qu'ils font (brouillons) | Temps estimé | Bloqueur |
|---|---|---|---|---|---|
| **A — aujourd'hui** | Lila → Plume (+ Lina visuel) | Rien | Angles et posts conseils par cible | 10–20 min de Maëlle | Aucun si pas de prix |
| **B — aujourd'hui/17** | Sol → Iris → Hugo | Lot fictif ; pas de données réelles | Repérage de signaux de besoin, qualification, approche « constat utile offert » | 20–30 min | Aucune donnée réelle sans accord ; pas de recherche web dans ces assistants |
| **C — 17/12** | Correctif `SAFETY_RULES` + fiches V1.1 + site public | Go de Maëlle + estimation Dot | Aligner partout 1 000 € / 1 490 € / 99 €×12 | 1 passe Lovable + mise à jour site | Crédits ; lien Stripe 99 €/mois sans fin à 12 mois |
| **D — après C** | Nova 11, Camille 10, Alba 20 | Pas encore dans les 10 assistants à brouillon | SEO, Google Maps, avis | 1 passe Lovable (ajout à la liste) | Crédits ; connecteurs Google = accord séparé |
| **E — plus tard** | Écho, Orphée (vocal), CAPIA 16 | Preuve du vocal entrant | Accueil téléphonique | À évaluer | Plateforme vocale non choisie pour la production |

**Ne pas promettre les 31 :** aujourd'hui, 10 assistants peuvent produire des brouillons IA ; 21 n'ont qu'un prompt rédigé.
