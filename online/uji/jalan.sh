# server tiruan + uji. $1 = folder gambar, $2 = akun | mabar | tutorial, $3 = bagian mabar a | b. FT = folder firebase-tools, NM = node_modules berisi firebase + rules-unit-testing
D=$(cd "$(dirname "$0")" && pwd); [ -e "$D/node_modules" ] || ln -s "$NM" "$D/node_modules"; K=$(mktemp -d)
if [ "$2" = mabar ]; then X="(timeout 60 node aturan-mabar.mjs ../../database.rules.json >$K/1 2>&1)& (timeout 100 node mabar.cjs $1 ${3:-a} >$K/2 2>&1; :>$K/3)&"
elif [ "$2" = tutorial ]; then X="(timeout 200 node main.cjs $1 t >$K/2 2>&1; :>$K/1; :>$K/3)&"
else X="(timeout 80 node aturan.mjs ../../firestore.rules >$K/1 2>&1)& (timeout 200 node main.cjs $1 a >$K/2 2>&1)& (timeout 200 node main.cjs $1 b >$K/3 2>&1)&"; fi
cd "$D/../.." && "$FT/node_modules/.bin/firebase" emulators:exec --only auth,firestore,database --project kail-rahasia "cd online/uji; $X wait; cat $K/1 $K/2 $K/3"
