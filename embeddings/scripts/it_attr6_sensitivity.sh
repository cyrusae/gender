#!/bin/bash
# Exploratory (PI 2026-12-22): Italian analyses with Project Implicit Italy's 6 + 6 Gender-Science attribute
# words (Uomo, Padre, Maschio, Nonno, Marito, Zio / Femmina, Zia, Moglie, Donna, Madre, Nonna;
# citation-audit/FOLLOW-UPS.md §1) instead of our 8 + 8 (which add ragazzo/ragazza, figlio/figlia).
# Runs in a sandbox copy so no frozen or primary output is touched; Italian outputs are copied to
# results/it_attr6_sensitivity/.
set -u
SB=${SB:-/private/tmp/claude-502/s/400714147553/scratchpad/sb_it6}
SRC="$(cd "$(dirname "$0")/.." && pwd)"
rm -rf "$SB"; mkdir -p "$SB/embeddings"
cp -R "$SRC/scripts" "$SRC/data" "$SRC/results" "$SB/embeddings/"
cp -RP "$SRC/external" "$SB/embeddings/"
ln -s "$(cd "$SRC/.." && pwd)/data" "$SB/data"
python3 - "$SB/embeddings/scripts/zhou_shift.py" <<'PY'
import sys
p=sys.argv[1]; s=open(p).read()
a='IT_M = ["uomo", "ragazzo", "padre", "nonno", "marito", "figlio", "zio", "maschio"]'
b='IT_F = ["donna", "ragazza", "madre", "nonna", "moglie", "figlia", "zia", "femmina"]'
assert a in s and b in s
s=s.replace(a,'IT_M = ["uomo", "padre", "maschio", "nonno", "marito", "zio"]  # Project Implicit Italy (sandbox)')
s=s.replace(b,'IT_F = ["femmina", "zia", "moglie", "donna", "madre", "nonna"]  # Project Implicit Italy (sandbox)')
open(p,"w").write(s)
PY
cd "$SB/embeddings/scripts"
R="uv run --no-project --python 3.12 --with numpy,pandas,scipy,scikit-learn,matplotlib,openpyxl python"
export OMP_NUM_THREADS=4
ok=1
step() { echo "=== START $*"; "$@" > "$SB/$(echo "$*" | tr ' =/' '___' | cut -c1-80).log" 2>&1; rc=$?; echo "=== END rc=$rc $*"; [ $rc -eq 0 ] || ok=0; }
step env PERSONS_LANG=it $R persons_zero_point.py
step env PERSONS_LANG=it ANCHORS_S7=1 $R persons_zero_point.py
step env B_LANGS=it $R stereo_probe.py
step env B_LANGS=it ANCHORS_S7=1 $R stereo_probe.py
step $R crime_probe.py it
step env ANCHORS_S7=1 $R crime_probe.py it
step env B_LANGS=it $R common_gender_check.py
step env B_LANGS=it ANCHORS_S7=1 $R common_gender_check.py
step $R it_valnorm.py
step $R inanimates_symmetry.py
step env PERSONS_LANG=it $R hub_csls_check.py
OUT="$SRC/results/it_attr6_sensitivity"; mkdir -p "$OUT"
for d in persons_zero_point_it persons_zero_point_it_s7 stereo_probe_it stereo_probe_it_s7 crime_probe_it crime_probe_it_s7 \
         common_gender_check_it common_gender_check_it_s7 gvalnorm_it inanimates_symmetry hub_csls_check_it; do
  [ -d "$SB/embeddings/results/$d" ] && rm -rf "$OUT/$d" && cp -R "$SB/embeddings/results/$d" "$OUT/"
done
cp "$SB"/*.log "$OUT/" 2>/dev/null
[ $ok -eq 1 ] && echo "=== IT6 ALL OK" || echo "=== IT6 HAD FAILURES"
