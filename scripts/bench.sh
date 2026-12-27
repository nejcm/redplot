#!/bin/sh
# Measures hover latency in a headless sway at scale 1 and 1.6667.
# Exits 0 only if every run drew the whole chart, has 100 valid samples and a submitted p95 under 16,000 us. Per-move logs land in build/bench_*.log.
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
for run in line scatter line_ptr scatter_ptr; do
  BLOOD_CC="$PWD/.wgpu/bin/wgpu-cc" scripts/blood build "demo.bench_$run.main" --release -o "build/bench_$run"
done
clang -O1 -Wall -o build/vptr tools/vptr.c -lwayland-client

# The window sits at 100,100, and these are the positions the bench expects.
moves='i=0; while [ $i -lt 115 ]; do echo "$((160 + i * 37 % 880)) $((140 + i * 53 % 200))"; sleep 0.04; i=$((i + 1)); done'
failed=0
rows=

# usage: measure <run> <scale> <resolution> <logical width> <logical height>
measure() {
  log=build/bench_$1_$2.log
  rm -f "$log"
  case $1 in
    *_ptr) cmd="build/bench_$1 > $log 2>&1 & app=\$!; sleep 1; { $moves; } | build/vptr $4 $5 & ptr=\$!; wait \$app; status=\$?; wait \$ptr && [ \$status -eq 0 ]" ;;
    *) cmd="build/bench_$1 > $log 2>&1" ;;
  esac
  if SCALE=$2 RES=$3 scripts/headless.sh "$cmd"; then verdict=pass; else verdict=FAIL failed=1; fi
  # Blood says this once when it leaves shapes out, and a partial chart would time too fast.
  if grep -q 'too large to draw whole' "$log" 2>/dev/null; then verdict=FAIL failed=1; fi
  header=$(grep '^valid ' "$log" 2>/dev/null || echo "${header:-}")
  result=$(sed -n '/^valid /{n;p;}' "$log" 2>/dev/null || true)
  rows="$rows$1 $2 $verdict ${result:-no result, see $log}
"
}
for run in line scatter line_ptr scatter_ptr; do
  measure $run 1 1280x720 1280 720
  measure $run 1.6667 2880x1800 1728 1080
done

printf 'run scale verdict %s\n%s' "$header" "$rows" | column -t
cpu=/sys/devices/system/cpu/cpu0/cpufreq
mains=$(cat "$(dirname "$(grep -l Mains /sys/class/power_supply/*/type | head -n 1)")/online" 2>/dev/null || echo unknown)
echo "governor $(cat $cpu/scaling_governor), EPP $(cat $cpu/energy_performance_preference), AC $mains"
exit $failed
