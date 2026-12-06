# Préparation à l'entretien

**Pourquoi pas simplement l'ambulance la plus proche ?** Une ambulance proche peut être encore occupée. Je compare l'heure d'arrivée possible en intégrant sa disponibilité.

**Comment gérer 10 appels avec seulement 5 ambulances ?** Chaque ambulance a un état (position et prochaine disponibilité). Après chaque affectation, l'état est mis à jour. L'appel suivant peut donc attendre la libération de l'ambulance.

**Pourquoi le glouton ?** Il est rapide, simple et constitue une référence interprétable. Il ne revient jamais sur ses choix précédents.

**Pourquoi beam search ?** Il explore plusieurs plans partiels plutôt qu'un seul. Une exploration exhaustive aurait 5^10 = 9 765 625 affectations possibles pour un ordre fixe. Je limite le faisceau à 500 plans pour réduire le coût de calcul. Ce n'est pas une preuve d'optimalité.

**Pourquoi pondérer le temps ?** Pour favoriser les urgences de priorité élevée sans ignorer les autres. Les valeurs 1, 2, 3 sont fictives; elles ne représentent pas un protocole de tri médical.

**Comment vérifier les résultats ?** Exécuter main.py, consulter metrics.json, puis lancer les tests. Les contraintes vérifiées comprennent les appels uniques, les horaires sans chevauchement et la cohérence des positions et des durées.

**Les résultats sont-ils généralisables ?** Non. Il s'agit d'un exemple synthétique. Le gain associe priorité et recherche en faisceau. Je comparerais aussi un glouton prioritaire et testerais de nombreux scénarios, dont des arrivées échelonnées.

**Quelles améliorations ?** Intégration d'un réseau routier, trafic, hôpitaux, catégories d'ambulances, disponibilité des équipes, seuils de délai, optimisation dynamique lors de nouveaux appels, et validation avec des experts.

## À faire avant d'envoyer
Exécuter le projet sur ton ordinateur, lire dispatch.py et modifier les données pour observer les effets. Explique seulement les choix que tu as compris, et indique honnêtement l'assistance utilisée si nécessaire.
