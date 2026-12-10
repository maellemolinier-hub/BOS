# Journal

## 2026-11-24 — Analyse de l'existant
- Revue Drive, Make, Brevo, pages campagne.
- Bottleneck : aucune prospection envoyée.
- Structure finalisée proposée (1 offre, 1 cible, 1 canal), en attente de validation.
- Correction : ~130 cold emails + 18 démos trouvés ; bottleneck = canal/approche, pas absence de prospection.
- 24/11 : Maëlle a pris l'offre HubSpot ; une autre session Claude la configure.
- 24/11 : HubSpot = CRM unique. Make « Nettoyage HubSpot » désactivé ; onglets 01 CRM + 03 Devis masqués ; CSV d'import HubSpot générés (Output/). 399 prospects 06 sans téléphone.
- 24/11 : Brevo abandonné → HubSpot Starter. 464 contacts Brevo (avec tél.) exportés en CSV ; scénario Make Sheet→Brevo désactivé. SMS : à envoyer depuis le téléphone (pas de SMS dans HubSpot Starter).
- 25/11 : structure exécutée — Sheet 4 onglets visibles, Make 1 scénario actif (Stripe), CGV V2 Drive, pages campagne corrigées (repo projet-site-pro, branche ccr-c4840165-if3xg9). Reste : pipeline HubSpot, imports, CGV trous, refonte site Lovable (à décider).
- 25/11 : Maëlle : site sur ChatGPT ; Pack = site + domaine ; SEO retiré ; priorité CAPIA orchestrateur + dashboard avant prospection. BOS signale le risque « construire avant de vendre ».
- 25/11 : correction — 3 sites internet déjà vendus et livrés. CRM + appel CAPIA prioritaire → scénario Make « CAPIA - Résultat appel vocal » réactivé.
- 25/11 : CGV V3 créées (adresse, TVA 293 B, Pack = site + domaine). Scénario CAPIA corrigé : recherche contact par tél/e-mail, note HubSpot à chaque appel, affaire pipeline (rdv/devis/commande), textes Pack sans SEO, lien CGV V3.
- 28/11 : import HubSpot via Make (scénario 8860546) : 863 contacts uniques.
- 28/11 : complément de 188 prospects 06 importé (lecture tronquée à 400 lignes corrigée). HubSpot = 1 051 contacts. Brevo entièrement exporté (466 = 464 + 1 test + compte perso).
- 10/12 : audit. HubSpot 1 061 contacts, 1 affaire (Capia resto 2 990 €, RDV). CAPIA→HubSpot modifié le 08/12 mais inactif + invalide. Scénario Sirene→Brevo réactivé (prochain run 15/12). Fuseau/devise HubSpot toujours US/USD. Aucune prospection depuis le 14/11.
- 10/12 : Sirene→Brevo coupé. CAPIA→HubSpot : syntaxe corrigée mais Make refuse toujours l'activation (3 erreurs de validation) — à ouvrir dans l'éditeur Make. PR #2 créée (branche → main). Fichiers Projet Claude envoyés.
- 10/12 : CAPIA→HubSpot réparé et actif. Cause : 3 formules de nettoyage (regex avec antislash) ajoutées par BOS le 25/11, refusées par Make. ChatGPT (08/12) a seulement adapté les champs au format Vapi + 1 guillemet mal échappé (corrigé). 4 appels en file d'attente conservés.
