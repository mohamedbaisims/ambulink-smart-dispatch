# AmbuLink — ING-01 | Dispatch intelligent

Prototype de test PFE. **Toutes les données sont fictives.** Le système affecte 10 appels simultanés à 5 ambulances, en simulant leur disponibilité et leurs déplacements sur une carte cartésienne en kilomètres.

## Exécution

Python 3.10+ ; aucune dépendance externe, aucun compte API.
```bash
python main.py
python -m unittest discover -s tests -v
```
Ouvrir `results/carte.html` dans le navigateur : sélection de la stratégie, filtre ambulance, détails interactifs des appels, chronologie et comparaison. Fonctionne hors ligne.

## Démarche (10 lignes)

1. Cinq ambulances et dix appels fictifs simultanés sont représentés par des coordonnées (x,y) en km.
2. Chaque appel possède une priorité synthétique allant de 1 (basse) à 3 (haute).
3. La distance euclidienne estime le déplacement, avec une vitesse constante de 40 km/h.
4. La référence gloutonne traite les appels selon leur identifiant et choisit la première arrivée possible.
5. Le départ d'une ambulance se fait au plus tôt à sa disponibilité et à l'heure de l'appel.
6. Après l'arrivée, elle reste occupée 18 minutes puis devient disponible à la position du patient.
7. L'optimisation traite les appels par priorité décroissante et explore les affectations via une recherche en faisceau de largeur 500.
8. Elle minimise la somme des temps de réponse multipliés par les priorités ; le meilleur résultat est comparé à la référence.
9. Les limites sont les distances à vol d'oiseau, l'absence de trafic, de transfert hospitalier, et la connaissance simultanée des appels.
10. Les améliorations incluent OSRM, la réoptimisation en temps réel, les compétences des équipages et des scénarios multiples.

## Modèle

Distance : d = sqrt((x2-x1)^2 + (y2-y1)^2).
Départ = max(heure de l'appel, disponibilité). Arrivée = départ + 60*d/40.
Réponse = arrivée - heure de l'appel. Fin = arrivée + 18.
Coût = somme(priorité × réponse). La moyenne pondérée divise ce coût par la somme des priorités.
La recherche en faisceau conserve au plus 500 plans à chaque étape, en essayant les 5 ambulances pour chacun. Complexité approximative O(N × B × A × log(B × A)) pour le tri, hors coût de copie des plans. Elle est heuristique, ne garantit pas l'optimum global et utilise un ordre fixé. Tous les appels sont disponibles à t=0 ; aucune information future inconnue n'est utilisée pour ce scénario.

## Résultats mesurés

| Indicateur | Glouton | Optimisation |
|---|---:|---:|
| Appels affectés | 10 | 10 |
| Réponse moyenne (min) | 12,57 | 11,95 |
| Réponse maximale (min) | 24,35 | 23,12 |
| Réponse haute priorité (min) | 17,65 | 1,88 |
| Réponse pondérée (min) | 14,03 | 8,63 |
| Distance totale (km) | 15,71 | 13,65 |

La moyenne pondérée diminue d'environ 38,4 %. Le temps des appels prioritaires diminue de 89,4 %. La comparaison combine deux changements (ordre de priorité et recherche en faisceau) : elle ne permet pas d'attribuer le gain au seul algorithme de recherche. Les chiffres concernent uniquement ce scénario construit pour illustrer la congestion ; ils ne constituent pas une validation sur des données réelles.

## Organisation

- `data/` : les deux CSV fictifs.
- `dispatch.py` : modèles, simulation, algorithmes et métriques.
- `main.py` : génération reproductible des résultats.
- `map_template.html` : interface interactive autonome.
- `results/` : carte, CSV des missions, métriques JSON et rapport des tests.
- `tests/` : cinq tests unitaires (taille des données, unicité des affectations, disponibilité, coût et reproductibilité).

Ce prototype ne doit pas être utilisé pour des interventions médicales réelles.
