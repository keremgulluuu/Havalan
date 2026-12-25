# bash karistir.sh LISTE CIKTI [ek seçenek]   (kod klasöründen)
P="$(cd .. && pwd -W)"; L=$1; O=$2; shift 2; cd "$HOME/.claude/skills/real-sfx"
PYTHONUTF8=1 python scripts/mix.py "$P/cikti/$L.json" --out "$P/cikti/$O.mp4" --target-lufs -14 --music-ref "$P/cikti/muzik.wav" "$@" 2>&1 | grep -E "^loudness|tonal|cues:|MISSING|rror|level:|overs|WARN|speech" | cut -c1-260
