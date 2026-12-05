# Plugins Dalamud de RootCaster

Le dépôt commun à tous mes plugins pour FINAL FANTASY XIV. Un seul lien à ajouter, et tous les
plugins ci-dessous apparaissent dans l'installateur, avec leurs mises à jour.

## Installer

1. En jeu, tape `/xlsettings` et ouvre l'onglet **Expérimental**.
2. Dans « Dépôts de plugins personnalisés », colle ce lien, clique sur **+** puis enregistre :

   ```
   https://raw.githubusercontent.com/Rootcaster/DalamudPlugins/main/repo.json
   ```

3. Tape `/xlplugins` et installe les plugins qui t'intéressent.

## Les plugins

| Plugin | Ce qu'il fait | Commande |
|---|---|---|
| [AetherGlyph](https://github.com/Rootcaster/AetherGlyph) | Le JDR AetherGlyph en jeu : fiche de personnage, jets annoncés dans le chat et outils du MJ. | `/aetherglyph` |
| [EntreChat](https://github.com/Rootcaster/EntreChat) | Une frise de temps pour régler une chorégraphie : textes, emotes et rappels privés qui partent tout seuls. | `/entrechat` |

## Comment ça marche

`repo.json` n'est pas écrit à la main. Toutes les heures, une action GitHub lit `plugins.txt`,
télécharge la dernière Release de chaque plugin et reconstruit le fichier avec `generer.py`.

Si un plugin a une pré-release GitHub plus récente que sa version normale, elle est proposée comme
**version de test** : Dalamud ne l'installe que chez ceux qui activent les versions de test de ce
plugin. Les autres gardent la version normale.

Pour ajouter un plugin : une ligne `propriétaire/dépôt` dans `plugins.txt`, et une ligne dans le
tableau ci-dessus. Le dépôt du plugin doit publier une Release contenant `latest.zip`.

## Mentions

Créations de fan gratuites et non officielles. Elles n'ont aucun lien avec Square Enix et ne sont
ni approuvées ni soutenues par elle. FINAL FANTASY XIV © SQUARE ENIX.
