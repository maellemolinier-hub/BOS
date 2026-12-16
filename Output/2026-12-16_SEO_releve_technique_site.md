# Relevé SEO technique — cap-entreprendre-france.fr (16/12/2026)

Lecture seule. Rien n'a été modifié sur le site. Sources : robots.txt, sitemap.xml et 23 pages lues depuis l'extérieur (comme Google). Je n'ai pas accès à la Search Console : les causes d'exclusion réelles ne sont pas visibles ici.

## Ce qui va bien
- robots.txt propre : tout est ouvert, sauf /configuration-capia, /espace-demandes et /api/. Il donne l'adresse du sitemap.
- sitemap.xml valide, 12 pages, toutes répondent 200.
- Une seule adresse principale : https://www.… (le site sans www redirige).
- Page inexistante : vraie erreur 404.
- Toutes les pages : langue fr, 1 seul titre H1 (sauf l'accueil), données structurées Organization + WebSite.
- Pages légères et rapides (0,3 à 0,8 s).

## À corriger, par ordre d'impact

| # | Problème | Pages | Impact | Correction proposée | Graphisme touché ? |
|---|---|---|---|---|---|
| 1 | Titre, description, canonique et image de partage placés dans le corps de la page, pas dans l'en-tête. Google peut ignorer la canonique et la description. | /offres/site-internet, /offres/assistants-ia, /metiers/restaurant (la page CAPIA Resto) | Fort | Remettre ces balises dans l'en-tête (comme /contact, qui est correct) | Non |
| 2 | 8 pages métiers liées depuis le site, mais redirigées **temporairement** (307) vers /offres/assistants-ia : immobilier, artisan, commerce, profession-liberale, hotel, beaute-bien-etre, formation, b2b-services, transport-vtc. Idem /offres/seo-contenus → /commander. | 9 adresses | Fort (persona 2 : tous les métiers) | Court terme : redirection permanente (301/308) ou retirer les liens. Mieux : créer une vraie page par métier, avec contenu utile (voir plan de Dot) | Non (contenu) |
| 3 | Prix 990 € dans le titre Google et la description | /offres/site-internet, /commander | Moyen (cohérence avec les nouveaux tarifs) | À aligner quand Maëlle valide les prix publics | Non |
| 4 | http → https en redirection **temporaire** (302), et 2 sauts pour http://cap-entreprendre-france.fr | Tout le site | Moyen | Redirection permanente (301) directe vers https://www… (réglage hébergeur / Cloudflare) | Non |
| 5 | 4 titres H1 sur l'accueil | Accueil | Faible à moyen | Garder 1 H1, passer les autres en H2 | Non (même apparence possible) |
| 6 | Blog sans aucun article | /blog | Fort à moyen terme | Articles « valeur d'abord » pour restaurateurs et artisans (lot contenu avec Dot) | Non |
| 7 | 4 images sans texte alternatif | Accueil | Faible | Ajouter un alt descriptif | Non |
| 8 | « Cap Entreprendre France » répété deux fois dans le titre | /mentions-legales | Faible | Corriger le titre | Non |
| 9 | Canonique de l'accueil sans « / » final, sitemap avec « / » | Accueil | Faible | Harmoniser | Non |
| 10 | Données structurées limitées (Organization) | Tout le site | Faible à moyen | Ajouter LocalBusiness / ProfessionalService (zone, horaires, téléphone) | Non |

## Ce que je n'ai pas pu vérifier
- Search Console (pages indexées, exclusions, requêtes réelles) : pas d'accès dans ma session.
- Google Business Profile : pas d'accès.
- Le code source du site public : le dépôt projet-site-pro n'est pas le site en ligne (pas de /metiers ni /offres). Il faut savoir où le site est construit avant de corriger.
