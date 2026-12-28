# Brusseleir

![Le mot Brusseleir, du plus fin au plus gras](documentation/brusseleir.png)

Une police aux bouts ronds, inspirée de l'Art nouveau. Bruxelloise ? Non, peut-être !

Commencée en 2012 par Carl Lambert, terminée en 2026. Cinq graisses, leurs italiques, et une version variable à l'essai. Elle est libre : utilisez-la partout, même pour un travail payé.

*English below.*

## L'installer

Téléchargez les dix fichiers du dossier [fonts/ttf](fonts/ttf), puis :

- **Mac** : ouvrez-les avec le Livre des polices.
- **Windows** : sélectionnez-les, clic droit, Installer.

Si vous aviez installé « Bruxelles », son ancien nom, supprimez-la d'abord.

## Sur un site web

Copiez le dossier [fonts/webfonts](fonts/webfonts) dans votre site, puis :

```html
<link rel="stylesheet" href="webfonts/brusseleir.css">
<style>body { font-family: Brusseleir, sans-serif }</style>
```

Chaque style pèse environ 30 Ko. Le navigateur ne charge que ceux que la page utilise.

## Les graisses

![Les cinq graisses et leurs italiques](documentation/graisses.png)

| Style | Valeur CSS |
|---|---|
| Light | 300 |
| SemiLight | 350 |
| Regular | 400 |
| Medium | 500 |
| Bold | 700 |

## Tout un brol d'options

![Les options OpenType, avant et après](documentation/options.png)

Elles sont éteintes au départ. En CSS, par exemple : `font-feature-settings: "onum"`.

| Code | Ce que ça fait |
|---|---|
| `frac` | Fractions. À activer seulement sur les fractions |
| `onum` | Chiffres elzéviriens, de hauteurs variées |
| `tnum` | Chiffres de même largeur, pour les tableaux |
| `ss01` | Ligatures ff, fi, fl, tt |
| `ss02` | Ligatures ch, ck, st |
| `ss03` | « a » rond (dans les italiques : « a » à deux étages) |
| `dlig` | IJ et ij néerlandais en une seule lettre |

## Les langues

Les langues d'Europe écrites en alphabet latin, dont le français, le néerlandais, l'allemand, l'anglais, l'espagnol, l'italien, le portugais, le polonais, le tchèque, le hongrois, le roumain, le turc et les langues nordiques.

## Voir plus

- [La présentation en PDF](documentation/presentation.pdf)
- `documentation/presentation.html` : la page de présentation, avec le plan des lettres. À télécharger, puis à ouvrir dans un navigateur.
- `documentation/curseur.html` : la version variable, à essayer.

## Les sources

- [sources/ufo](sources/ufo) : les dix styles en UFO 3, un format ouvert pour les logiciels de dessin de polices. Le calque principal contient le contour, le calque de fond la ligne d'axe de chaque trait.
- [sources/fabrication](sources/fabrication) : les vrais fichiers de travail. `sh build.sh` refait toutes les polices, sur Mac, en une minute environ. Il faut Python 3, et Node pour les polices web.

## Comment elle a été faite

Dessinée par Carl Lambert à partir de 2012, complétée en 2026 avec l'aide de Claude, une IA d'Anthropic, sous sa direction.

## Licence

[SIL Open Font License 1.1](OFL.txt). Vous pouvez utiliser, modifier et partager la police. Vous ne pouvez pas la vendre seule. Les versions modifiées gardent la même licence.

---

## English

Brusseleir is a rounded typeface inspired by Art Nouveau, started in 2012 by Carl Lambert and named after the dialect of Brussels. Five weights with italics, plus trial variable fonts.

- **Desktop**: install the ten files in [fonts/ttf](fonts/ttf).
- **Web**: copy [fonts/webfonts](fonts/webfonts) and link `brusseleir.css`.
- **Sources**: UFO 3 files in [sources/ufo](sources/ufo), build scripts in [sources/fabrication](sources/fabrication) (macOS only).
- **How it was made**: Drawn by Carl Lambert from 2012, completed in 2026 with the help of Claude, an AI by Anthropic, under Carl's direction.
- **License**: [SIL Open Font License 1.1](OFL.txt).
