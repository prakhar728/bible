#!/bin/sh
# Reads the shared index. Needs curl and tar.
#   get.sh find "spread out requests" "live updates"   cards that match, best first
#   get.sh areas                                       every topic, one line each, with what it's about
#   get.sh names <topic-id> <topic-id> ...             the cards in those topics, just ids and names
#   get.sh tree <id> [levels]                          the choices a card opens: Solana, then languages, then test tools
#   get.sh pool <folder> <id>:<levels> ...             puts a card and all the options under it in <folder>/pool.json
#   get.sh topic <topic-id>                            every card in one topic, one line each
#   get.sh cards <folder> <id> <id> ...                prints those cards, saves their pictures in <folder>/pictures
# Searching happens on this computer: what you search for is never sent anywhere.
# Set BIBLE_INDEX to a local index folder to use that instead.
ok() { case $1 in ''|*[!A-Za-z0-9-]*) echo "Not a valid id: $1" >&2; return 1;; esac; }
repo=prakhar728/bible; home="${XDG_CACHE_HOME:-$HOME/.cache}/bible"
# Downloads the whole index in one go and keeps it for a day, so everything after that is instant.
load() {
  [ -n "$BIBLE_INDEX" ] && return
  BIBLE_INDEX=$home/index; [ -n "$(find "$home/fresh" -mmin -1440 2>/dev/null)" ] && [ -s "$BIBLE_INDEX/find.txt" ] && return
  mkdir -p "$home" && new=$(mktemp -d "$home/new.XXXXXX") || return 1
  if curl -fsL -m 90 "https://codeload.github.com/$repo/tar.gz/refs/heads/main" -o "$new/all.tgz" 2>/dev/null; then mkdir "$new/all" && tar -xzf "$new/all.tgz" -C "$new/all" --strip-components=1 2>/dev/null
  # While the repository is private, a GitHub login that can read it works too.
  else GIT_TERMINAL_PROMPT=0 git -c credential.helper= -c credential.helper='!gh auth git-credential' clone -q --depth 1 "https://github.com/$repo" "$new/all" 2>/dev/null; fi
  if [ -s "$new/all/index/find.txt" ]; then rm -rf "$home/index"; mv "$new/all/index" "$home/index" && touch "$home/fresh"
  elif [ -s "$BIBLE_INDEX/find.txt" ]; then echo "Could not get the newest index, so this is the last copy." >&2; fi
  rm -rf "$new"; [ -s "$BIBLE_INDEX/find.txt" ]
}
file() { cat "$BIBLE_INDEX/$1" 2>/dev/null; }
lost() { echo "Could not reach the shared index." >&2; exit 1; }
cmd=$1; [ $# -gt 0 ] && shift
case $cmd in names|areas|tree|pool|topic|find|cards) load || lost;; esac
case $cmd in
areas) t=$(file topics.json) || lost; printf '%s\n' "$t" | sed -n 's/^{"id": "\([^"]*\)", "name": "\([^"]*\)", "about": "\([^"]*\)",.* "cards": \([1-9][0-9]*\).*/\1 | \2 | \4 cards | \3/p';;
names) [ $# -gt 0 ] || { echo "Say which topics. Run areas to see them." >&2; exit 2; }; all=$(file find.txt) || lost
  # The name is added only where the id doesn't already say it.
  for t in "$@"; do ok "$t" || exit 2; printf '%s\n' "$all" | awk -F' [|] ' -v t="$t" '$2==t{n=tolower($3);gsub(/[^a-z0-9]+/,"-",n);gsub(/^-|-$/,"",n);printf "%s%s",(c++?", ":t": "),(n==$1?$1:$1" ("$3")")}END{print c?"":"No such topic: "t}'; done;;
tree|pool) command -v python3 >/dev/null 2>&1 || { echo "This needs Python 3." >&2; exit 1; }; python3 "$(dirname "$0")/branch.py" "$BIBLE_INDEX" "$cmd" "$@";;
topic) ok "$1" || exit 2; all=$(file find.txt) || lost; printf '%s\n' "$all" | awk -F' [|] ' -v t="$1" '$2==t';;
find) all=$(file find.txt) || lost
  for q in "$@"; do echo "# $q"; printf '%s\n' "$all" | awk -F' [|] ' -v q="$q" '
    function stem(w){sub(/(ings?|ed|es|s|y)$/,"",w);if(length(w)>3&&substr(w,length(w))==substr(w,length(w)-1,1))w=substr(w,1,length(w)-1);return substr(w,1,7)}
    BEGIN{n=split("who where people person user one two own after before while keep",z," ");for(i=1;i<=n;i++)soft[stem(z[i])]=1;n=split("a an the to of in on it is i we want need some way so that for and or my me us with when all are be do have from this them they can how like thing something make get just not no if by at what why does go goes going up out off then their your you let s t m",x," ");for(i=1;i<=n;i++)stop[x[i]]=1
      q=tolower(q);gsub(/[^a-z0-9]+/," ",q);n=split(q,x," ");for(i=1;i<=n;i++)if(!(x[i] in stop))want[stem(x[i])]=1}
    # Rare words count for more than common ones, so "blurry" beats "background".
    {split("",hit);for(f=3;f<=6;f++){v=tolower($f);gsub(/[^a-z0-9]+/," ",v);m=split(v,y," ");for(i=1;i<=m;i++){k=stem(y[i]);if((k in want)&&!((k,f) in hit)){hit[k,f]=1;if(!((k,0) in hit)){hit[k,0]=1;df[k]++};pts[NR,k]+=(f==3?4:f==6?1:3)}}};line[NR]=$1" | "$2" | "$3" | "$4}
    END{for(r=1;r<=NR;r++){s=0;c=0;for(k in want)if((r,k) in pts){w=(k in soft)?.4:1;s+=w*pts[r,k]*log(1+NR/df[k]);c+=w};s*=c;if(s>3)printf "%07.2f %s\n",s,line[r]}}' | sort -r | head -8 | cut -c9-; done;;
cards) dir=$1; shift; mkdir -p "$dir/pictures" || exit 1; bad=0
  for id in "$@"; do ok "$id" || { bad=1; continue; }
    c=$(file "cards/$id.json") && [ -n "$c" ] || { echo "No card: $id" >&2; bad=1; continue; }
    printf '%s\n' "$c"; for p in $(printf '%s' "$c" | grep -o '"pictures/[A-Za-z0-9_-]*\.[a-z]*"' | tr -d '"'); do cp "$BIBLE_INDEX/$p" "$dir/$p" || bad=1; done; done; exit $bad;;
*) sed -n '2,11p' "$0" | sed 's/^# *//'; exit 2;; esac
