# server tiruan + semua uji. FT = folder firebase-tools, NM = node_modules berisi firebase + rules-unit-testing
D=$(cd "$(dirname "$0")" && pwd); [ -e "$D/node_modules" ] || ln -s "$NM" "$D/node_modules"
cd "$D/../.." && "$FT/node_modules/.bin/firebase" emulators:exec --only auth,firestore --project kail-rahasia "cd online/uji; (timeout 80 node aturan.mjs ../../firestore.rules >/tmp/kr1 2>&1)& (timeout 95 node main.cjs $1 a >/tmp/kr2 2>&1)& (timeout 95 node main.cjs $1 b >/tmp/kr3 2>&1)& wait; cat /tmp/kr1 /tmp/kr2 /tmp/kr3"
