#!/bin/bash
# Prépare l'essai dans .travail/ : le back v0.1.0, le même avec la v0.2.0, Python 3.15 et PostgreSQL 18.
# Il faut git, uv et npm. Rien n'est écrit dans les dépôts.
set -e
ICI=$(cd "$(dirname "$0")" && pwd); T=$ICI/.travail; mkdir -p "$T"; cd "$T"
[ -d v01 ] || git clone -q --branch v0.1.0 --depth 1 https://github.com/WDAWT/back v01 2>/dev/null
rm -rf v02; cp -r v01 v02; cp -r "$ICI/../back/." v02/
[ -d venv ] || uv venv -q --python 3.15 venv
# argon2 est remplacé par un faux dans l'essai : on s'en passe, car il demande un compilateur.
(cd v01 && uv export -q --frozen --all-groups --no-hashes --no-emit-project | grep -v -i "^argon2" > "$T/besoins.txt")
VIRTUAL_ENV=$T/venv uv pip install -q --no-deps -r besoins.txt
npm install --silent --prefix "$T" --no-save @embedded-postgres/linux-x64@18.7.0-beta.19
rm -rf /var/tmp/wdawt-pg; mkdir -p /var/tmp/wdawt-pg
cp -r node_modules/@embedded-postgres/linux-x64/native /var/tmp/wdawt-pg/native
[ "$(id -u)" = 0 ] && chown -R nobody /var/tmp/wdawt-pg
chmod +x /var/tmp/wdawt-pg/native/bin/*
bash "$ICI/pg.sh" start
