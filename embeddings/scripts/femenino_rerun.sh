#!/bin/bash
# Rerun every analysis that uses the Spanish native attribute words after the corrected list switched to
# *femenino* (PI 2026-12-21, Z37). Previous outputs (tío + femenina): results/femenina_sensitivity/.
cd "$(dirname "$0")"
R="uv run --no-project --python 3.12 --with numpy,pandas,scipy,scikit-learn,matplotlib,openpyxl python"
export OMP_NUM_THREADS=4
ok=1
step() { echo "=== START $*"; "$@" > "../results/femenino_rerun_logs/$(echo "$*" | tr ' =/' '___').log" 2>&1; rc=$?; echo "=== END rc=$rc $*"; [ $rc -eq 0 ] || ok=0; }
mkdir -p ../results/femenino_rerun_logs
step $R zhou_shift.py
step $R zhou_zero_point.py es
step $R zhou_construct.py
step $R zhou_sec43_44.py
step $R c1_run.py es
step $R gvalnorm_run.py es
step $R gvalnorm_orth.py es
step $R crime_probe.py es
step env ANCHORS_S7=1 $R crime_probe.py es
step $R stereo_probe.py
step env ANCHORS_S7=1 $R stereo_probe.py
step $R persons_zero_point.py
step env ANCHORS_S7=1 $R persons_zero_point.py
step $R common_gender_check.py
step env ANCHORS_S7=1 $R common_gender_check.py
step $R hub_csls_check.py
step $R inanimates_symmetry.py
step $R dealign_figure.py
step $R paperA_figures.py
step $R paperB_appendix_lists.py
step $R paperB_appendix_results.py
[ $ok -eq 1 ] && echo "=== FEMENINO RERUN ALL OK" || echo "=== FEMENINO RERUN HAD FAILURES"
