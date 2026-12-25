#!/bin/bash
# PostgreSQL 18 jetable, sur le port 55432 : pg.sh start | stop. Il refuse de tourner en root : il passe alors par « nobody ».
P=/var/tmp/wdawt-pg; N=$P/native; D=$P/data
lance() { if [ "$(id -u)" = 0 ]; then su nobody -s /bin/bash -c "$1"; else bash -c "$1"; fi; }
case $1 in
 start) [ -d $D ] || lance "$N/bin/initdb -D $D -U wdawt -A trust -E UTF8 --locale=C.UTF-8" >/dev/null
        lance "$N/bin/pg_ctl -D $D -o '-p 55432 -k $P' -l $P/log -w start" | tail -1;;
 stop) lance "$N/bin/pg_ctl -D $D -w stop" | tail -1;;
 *) echo "pg.sh start | stop"; exit 1;;
esac
