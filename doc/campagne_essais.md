
# Campagne d'essais – Projet 8

## 1. Objectif

Cette campagne vise à étudier l'intégration et le fonctionnement
de deux architectures de commande, centralisée et décentralisée,
pour un système de trois drones simulés sous ROS 2.

## 2. Conditions des essais

- Date : 9 décembre 2026.
- Environnement : Ubuntu, ROS 2 Lyrical.
- Nombre de drones simulés : 3.
- Modèle : cinématique simplifié.
- Scénario : formation triangulaire stationnaire.
- Durée d'exécution demandée : 40 s.
- Mise en formation progressive : 10 s de temps simulé.
- Pas de simulation nominal : 0,01 s.
- Fréquence nominale : 100 Hz.
- Gain de suivi Kp : 1,2.
- Gain de formation Kc : 0,3.
- Vitesse maximale simulée : 1,5 m/s.
- Format d'enregistrement : rosbag2 (MCAP).

Les deux architectures utilisent les mêmes conditions initiales,
les mêmes références et le même modèle de simulation.

## 3. Essai 1 : architecture centralisée

Un nœud central reçoit les positions et les références
des trois drones simulés et calcule les trois commandes.

Enregistrement :
[data/rosbags/essai_centralise_02](../data/rosbags/essai_centralise_02)

## 4. Essai 2 : architecture décentralisée

Trois instances indépendantes du nœud agent_node sont utilisées.
Chaque agent calcule sa propre commande à partir de ses données
et des données de ses voisins disponibles sur les topics ROS 2.

Enregistrement :
[data/rosbags/essai_decentralise](../data/rosbags/essai_decentralise)

## 5. Résultats des enregistrements

| Indicateur | Centralisée | Décentralisée |
|---|---:|---:|
| Nœuds de commande | 1 | 3 |
| Durée du rosbag (s) | 221,25 | 75,42 |
| Messages enregistrés | 72103 | 21359 |
| Positions par drone | 3768 | 2370 |
| Références par drone | 3768 | 2370 |
| Commandes drone 1 | 16491 | 2372 |
| Commandes drone 2 | 16491 | 2372 |
| Commandes drone 3 | 16491 | 2373 |
| Taille du rosbag (Mio) | 7,5 | 2,5 |
| Topics principaux présents | 9/9 | 9/9 |
| Événements de perte enregistrés | 0 | 0 |

## 6. Observations

Les deux architectures ont été exécutées sous ROS 2.
Les positions, les références et les commandes des trois drones
ont été enregistrées.

Les durées des rosbags sont supérieures à la durée d'exécution
demandée, car l'enregistrement a commencé avant la simulation.

Dans le cas centralisé, le contrôleur a également continué
à publier après l'arrêt du simulateur.

La différence du nombre de messages de position indique
une différence de fréquence effective d'exécution.

## 7. Limites

- Les essais sont réalisés uniquement en simulation numérique.
- Le modèle ROS 2 est distinct du banc d'essai Vicon HTML.
- Les perturbations et les retards réseau ne sont pas étudiés.
- La fréquence nominale de 100 Hz n'est pas garantie.
- Les erreurs de suivi doivent encore être extraites des rosbags.
- Les nombres de messages ne permettent pas, à eux seuls,
  de conclure sur les performances relatives des architectures.

## 8. Conclusion

Cette campagne constitue une première validation fonctionnelle
de l'intégration des architectures centralisée et décentralisée
sous ROS 2, ainsi que de l'enregistrement des données associées.
