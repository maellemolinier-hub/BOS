"""Lot de prospects depuis le registre officiel (recherche-entreprises.api.gouv.fr).
Exclut : opposition à la prospection commerciale, diffusion restreinte, grandes entreprises,
et les métiers de Maëlle et voisins (web, informatique, pub/marketing, conseil, design, édition logicielle).
Usage : python3 lot_prospects.py <departement> <codes NAF séparés par virgule> <taille> <fichier csv>"""
import csv, json, subprocess, sys, time, urllib.parse
EXCLUS = ("58.2", "62.", "63.", "70.2", "73.", "74.1", "74.2")  # métier de Maëlle + connexes
dep, nafs, taille, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
lignes, vus, page = [], set(), 1
while len(lignes) < taille and page <= 20:
    q = urllib.parse.urlencode({"activite_principale": nafs, "departement": dep, "etat_administratif": "A",
                                "per_page": 25, "page": page, "minimal": "false"})
    d = json.loads(subprocess.run(["curl", "-s", "--retry", "5", "--retry-all-errors", "--retry-delay", "2", f"https://recherche-entreprises.api.gouv.fr/search?{q}"], capture_output=True, text=True, check=True).stdout)
    if not d["results"]: break
    for r in d["results"]:
        naf = r.get("activite_principale") or ""
        if (r.get("opposition_diffusion_commerciale") or r.get("statut_diffusion") != "O"
                or naf.startswith(EXCLUS) or r.get("categorie_entreprise") in ("ETI", "GE")
                or (r.get("nombre_etablissements_ouverts") or 1) > 3):
            continue
        for e in r.get("matching_etablissements", [])[:1]:
            if not str(e.get("code_postal", "")).startswith(dep) or r["siren"] in vus: continue
            vus.add(r["siren"])
            nom = e.get("nom_commercial") or r.get("nom_complet")
            ville = e.get("libelle_commune") or ""
            maps = "https://www.google.com/maps/search/" + urllib.parse.quote(f"{nom} {e.get('adresse','')}")
            lignes.append({"restaurant": nom, "raison_sociale": r.get("nom_complet"), "naf": naf,
                           "adresse": e.get("adresse"), "ville": ville, "creation": r.get("date_creation"),
                           "lien_google_maps": maps, "constat": "", "contact": "", "statut": "a_verifier"})
    page += 1; time.sleep(1.5)
lignes.sort(key=lambda x: x["creation"] or "", reverse=True)  # les plus récents d'abord
lignes = lignes[:taille]
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(lignes[0].keys())); w.writeheader(); w.writerows(lignes)
print(len(lignes), "prospects ->", out)
