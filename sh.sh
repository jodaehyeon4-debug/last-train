cd /root/w/train; node build.mjs dev && timeout 200 node tools/shot.mjs out/a "$@" | grep -v "^ok\|404"; ../v/bin/python tools/grid.py out/a $# out/g.jpg
