#!/bin/sh
# Refait toutes les polices dans ./build, a partir de src/. Mac seulement (l'epaisseur est tracee par CoreGraphics).
# Il faut python3 ; node seulement pour les polices web. Compter environ une minute.
set -e
cd "$(dirname "$0")"
[ -e build ] && { echo "Le dossier build existe deja : renommez-le ou supprimez-le d'abord."; exit 1; }
mkdir -p build/ttf build/variable build/webfonts build/ufo build/r
cp -R src build/src
B="$PWD/build"
# Largeur du trait : 2 Light, 3.5 SemiLight, 5 Regular, 6 Medium, 7 Bold
for d in vf vi; do
  for w in 2 3.5 5 6 7; do
    mkdir -p "$B/$d/$w"
    ( if [ $d = vi ]; then export ITA=10 CURS=1; fi; SW=$w python3 "$B/src/fontd.py" "$B" "$B/$d/$w" > "$B/$d/$w/journal.txt" 2>&1 ) &
  done
  wait
done
cp "$B"/v[fi]/*/Brusseleir-*.ttf "$B/r/"
[ "$(ls "$B/r" | wc -l)" -eq 10 ] || { echo "Il manque des polices : voir les journal.txt dans build/vf et build/vi."; exit 1; }
cp "$B"/r/*.ttf "$B/ttf/"
python3 "$B/src/fontvar.py" "$B" "$B/variable/Brusseleir-Variable.ttf"
python3 "$B/src/fontvar.py" "$B" "$B/variable/Brusseleir-Variable-Italic.ttf" i
for d in vf vi; do for w in 2 3.5 5 6 7; do
  f=$(ls "$B/$d/$w"/Brusseleir-*.ttf); python3 "$B/src/ufo.py" "$f" "$B/$d/$w/d.pk" "$B/ufo/$(basename "$f" .ttf).ufo"
done; done
if command -v node >/dev/null; then
  for f in "$B"/ttf/*.ttf "$B"/variable/*.ttf; do node "$B/src/woff2.js" "$f" "$B/webfonts/$(basename "$f" .ttf).woff2"; done
fi
echo "Termine : build/ttf, build/variable, build/webfonts, build/ufo"
