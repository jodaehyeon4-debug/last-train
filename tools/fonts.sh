# 화면에 쓰는 글자만 남긴 글꼴 만들기
cd /root/w/train; cat src/*.js static/index.html > /tmp/chars.txt; printf ' !"#$%%&()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[]_abcdefghijklmnopqrstuvwxyz{|}~·…「」▲▼←→─ㅡ가나다라마바사아자차카타파하' >> /tmp/chars.txt
sub(){ ../v/bin/python tools/subset.py "$1" "$2" static/assets/f/$3.woff2; }
N=node_modules/@fontsource
sub $N/gowun-batang/files/gowun-batang 400 gb; sub $N/gowun-batang/files/gowun-batang 700 gbb; sub $N/song-myung/files/song-myung 400 sm; sub $N/noto-sans-kr/files/noto-sans-kr 400 ns; sub $N/noto-sans-kr/files/noto-sans-kr 700 nsb; ls -la static/assets/f
