# NovaKeyStore · Contrat pré-stable

[English](README.en.md) · Contrats locaux [FR](novaOS/docs/novakeystore/contrat.fr.md) · [EN](novaOS/docs/novakeystore/contrat.en.md)

**Lot 09A, documentation uniquement.** La décision du 28 novembre 2026 impose un service de garde avant v0.30.0. Ce dépôt décrit les opérations envisagées. Il ne livre aucun service, sélecteur, client, clé ou garantie de garde qualifiée.

NovaAuth authentifie le principal et la session. Le contrat réserve à NovaKeyStore la décision d’usage pour une instance, une opération et une version de clé. Les droits de lecture, d’usage et d’administration restent distincts. Aucun droit implicite de root. Les mécanismes de possession et de récupération d’Auth, le stockage P9, les clients réseau, les contrats SDK, les mécanismes privilégiés Kernel et les politiques système gardent leurs propriétaires.

## Lire les contrats dans leur contexte

Les deux fichiers locaux se renvoient directement l’un à l’autre. Leur lien relatif vers `../api-publiques/contrat.*.md` exige l’arborescence complète. Pour suivre ce lien, ouvrir les versions publiques ci-dessous. Le texte original reste intact.

| Document | Révision publique immuable |
|---|---|
| NovaKeyStore | [FR](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/novakeystore/contrat.fr.md) · [EN](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/novakeystore/contrat.en.md) |
| Contrat public transversal | [FR](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/contrat.fr.md) · [EN](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/contrat.en.md) |
| NovaFS | [Limites de récupération](https://github.com/NaviStorm/NovaOS/blob/5216a8008ffb96a18d2df03f228acb9d10bd2bce/novaFS/docs/novafs-recovery.md) |
| NovaOS | [Registre](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/registre.csv) · [Historique natif](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/catalogue/historique-natif.csv) · [Reproduction](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/catalogue/reproduction.md) |

Les six renvois vers des objets Git des deux contrats ont été vérifiés à leurs révisions. La disponibilité des trois citations web communes (TCG et Android) reste non vérifiée. Leurs contenus et droits respectifs restent chez leurs éditeurs.

## Périmètre et provenance

Base publique NovaOS `23a80e9e43ec57871b0205628e01f20d03eb3257`. Deux contrats, 29 386 octets. La [notice MIT](novaOS/LICENSE) de 1 066 octets accompagne la distribution. Conserver le copyright et la permission MIT. Les trois fichiers sont en mode Git `100644`. Dans l’assemblage, NovaSDK fournit déjà cette notice. Les copies identiques sous `components/LICENSE` et dans le catalogue restent hors projection.

La [correspondance](migration/history.tsv) décrit les 663 ancêtres, base comprise. Chaque ligne donne le SHA source, les parents d’origine, le SHA projeté applicable et le motif. Les 32 états `outside` précèdent les chemins retenus et ont une cible vide. Les 628 états `unchanged` héritent de la projection. Trois états `projected` conservent les octets des auteurs, commetteurs, dates, décalages et messages. Seuls arbres et parents sont recalculés. Aucun parent NovaOS ne figure dans le graphe livré.

| NovaOS | Projection | Apport |
|---|---|---|
| `3294ebf48849de02b97e57b6990205ed66b891dd` | `1d0debfd29da165911ad27976148364e157afef7` | Notice à son chemin actuel, identique à la [notice racine antérieure](https://github.com/NaviStorm/NovaOS/blob/ded57a4734ba3d008b819e57821ed87afd6c9807/LICENSE) |
| `995aad4dbec8d722f276ac0f9134917738189e86` | `b6b0bc3e6d2a58b38cfae2a060a7cb7d1efd4ce7` | Entrée des contrats bilingues |
| `ba398f73d57c37738fabfc0e0f1fae6bbee55532` | `8262966181de767859a74d637e6228d1f2bed515` | Seuls les deux liens de récupération NovaFS changent |

Les premières versions intégrées des deux contrats correspondent aux objets de la [révision latérale](https://github.com/NaviStorm/NovaOS/blob/797c132921feaceb7b5c10dbf0b5c0b65bac5e02/novaOS/docs/novakeystore/contrat.fr.md) `797c132921feaceb7b5c10dbf0b5c0b65bac5e02` et de la [référence du catalogue](https://github.com/NaviStorm/NovaOS/blob/cc4f80099881c580d7c8d3632b55a0ee641fa7be/novaOS/docs/api-publiques/registre.csv) `cc4f80099881c580d7c8d3632b55a0ee641fa7be`. Ces lignées sont citées sans import. Le catalogue et ses objets historiques restent chez NovaOS.

## Vérification et limites

Le [relevé](migration/inventory.json) associe chaque opération à sa position dans chaque langue, à son identifiant et à son droit. Les quinze propositions concordent avec le registre et le catalogue. `keystore.audit` identifie l’opération `keystore.watch`. La référence supplémentaire `identity.crypto` appartient au domaine identité. Les statuts restent `proposed`, `IPC-proposed`, `design`, `pre-v0.30.0`, `not-run`, sans sélecteur. La concordance des noms ne démontre ni équivalence sémantique complète ni fonctionnement.

Ce lot vérifie les octets, modes, droits de redistribution, liens Git, historique, filiation et correspondances. La [preuve 08C](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/components/raccordement/novaauth/retrait/evidence/abi.txt) est réutilisée après contrôle des vingt empreintes. Ses neuf contrôles ABI, 48 sélecteurs existants et cinq contrôles des fiches restent historiques. Aucune compilation, suite fonctionnelle, exécution invitée ou physique dans ce lot documentaire.

Depuis cette livraison, utiliser Python 3.9 ou ultérieur et Git avec un magasin NovaOS complet incluant les deux révisions latérales ci-dessus. La [vérification](migration/verify.py) lit les objets Git hors ligne. La première commande contrôle aussi les fichiers du répertoire courant.

```sh
shasum -a 256 -c migration/SHA256SUMS
python3 -IB migration/verify.py "$NOVAOS"
```

Définir `NOVAOS` comme chemin du dépôt historique. Le [manifeste](migration/SHA256SUMS) couvre tous les fichiers sauf lui-même. Les deux empreintes de liste de l’inventaire utilisent les chemins triés, une ligne UTF-8 par fichier, SHA-256 hexadécimal minuscule, deux espaces, chemin relatif et LF. La seconde liste ajoute la notice. Les sommes locales ne constituent pas une signature.

La restauration depuis les archives chiffrées du SSD a permis de vérifier les objets nécessaires et l’index dans un magasin indépendant. La restauration des autres états inchangés reprend les preuves antérieures dans leur portée. Elle ne garantit aucune restitution de secret non exportable. Pour revenir au contexte complet, lire les contrats à la base publique ci-dessus. Aucun verrou, retrait ou changement du registre NovaOS dans ce lot. Un futur raccordement documentaire devra préserver les chemins du registre et l’autorité SDK sur la notice, après revue.
