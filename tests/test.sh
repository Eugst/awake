#!/usr/bin/env bash
# Plain-bash tests for awake. Run: ./tests/test.sh
set -u

ROOT=$(cd "$(dirname "$0")/.." && pwd)
AWAKE="$ROOT/awake"
pass=0 fail=0

ok() { pass=$((pass + 1)); printf '  ok  %s\n' "$1"; }
no() { fail=$((fail + 1)); printf '  FAIL %s\n       %s\n' "$1" "$2"; }

eq() { # eq NAME EXPECTED ACTUAL
	if [ "$2" = "$3" ]; then ok "$1"; else no "$1" "expected '$2', got '$3'"; fi
}

has() { # has NAME NEEDLE HAYSTACK
	case "$3" in *"$2"*) ok "$1" ;; *) no "$1" "'$2' not in: $3" ;; esac
}

# holding PATTERN: is there a live sleep assertion owned by awake right now?
holding() {
	case "$(uname -s)" in
		Darwin) pmset -g assertions | grep -q "caffeinate command-line tool" ;;
		Linux) systemd-inhibit --list --no-pager 2>/dev/null | grep -q awake ;;
	esac
}

echo "parse_duration"
# shellcheck source=SCRIPTDIR/../awake
AWAKE_SOURCED=1 source "$AWAKE"
for c in "2h:7200" "30m:1800" "45s:45" "1h30m:5400" "1h30m15s:5415" "1.5h:5400" \
	"90:5400" "2H:7200" " 10m :600" "0.5m:30" "forever:0" "inf:0" "0:0"; do
	eq "${c%%:*}" "${c##*:}" "$(parse_duration "${c%%:*}")"
done
for bad in "" "abc" "2x" "h" "1h-5m" "-5" "0s" "10m5"; do
	if parse_duration "$bad" >/dev/null; then no "rejects '$bad'" "accepted"; else ok "rejects '$bad'"; fi
done

echo "format_duration"
eq 0 "0s" "$(format_duration 0)"
eq 59 "59s" "$(format_duration 59)"
eq 61 "1m 1s" "$(format_duration 61)"
eq 3600 "1h 0m 0s" "$(format_duration 3600)"
eq 5415 "1h 30m 15s" "$(format_duration 5415)"

echo "cli"
has "--version" "awake " "$("$AWAKE" --version)"
has "--help" "Usage:" "$("$AWAKE" --help)"
out=$("$AWAKE" 2x 2>&1); rc=$?
eq "bad duration exits 2" 2 "$rc"; has "bad duration message" "bad duration" "$out"
out=$("$AWAKE" --nope 2>&1); eq "unknown option exits 2" 2 "$?"
out=$("$AWAKE" -t 0 2>&1); eq "bad interval exits 2" 2 "$?"
out=$("$AWAKE" -w 999999 2>&1); eq "missing pid exits 2" 2 "$?"

echo "runtime"
start=$(date +%s)
out=$("$AWAKE" 2s 2>&1); rc=$?
el=$(($(date +%s) - start))
eq "timed run exits 0" 0 "$rc"
has "timed run reports done" "sleep allowed again" "$out"
if [ "$el" -ge 2 ] && [ "$el" -le 4 ]; then ok "timed run lasts ~2s ($el s)"; else no "timed run duration" "$el s"; fi
holding && no "assertion released after timed run" "still held" || ok "assertion released after timed run"

out=$("$AWAKE" -- sh -c 'exit 7' 2>&1)
eq "command exit code passes through" 7 "$?"
out=$("$AWAKE" -- sh -c 'pmset -g assertions 2>/dev/null | grep -c "caffeinate command-line tool" || systemd-inhibit --list --no-pager | grep -c awake')
has "assertion held while command runs" "1" "$out"

sleep 3 &
w=$!
start=$(date +%s)
"$AWAKE" -q -w "$w"; rc=$?
el=$(($(date +%s) - start))
eq "--wait exits 0" 0 "$rc"
if [ "$el" -le 5 ]; then ok "--wait ends with the process"; else no "--wait" "took $el s"; fi

# Job control on, so the background job doesn't start with SIGINT ignored
# (non-interactive bash does that to '&' jobs) and behaves like Ctrl+C.
set -m
"$AWAKE" -q forever &
p=$!
set +m
sleep 1.5
holding && ok "assertion held while running" || no "assertion held while running" "not found"
kill -INT "$p"; wait "$p"; rc=$?
eq "Ctrl+C exits 130" 130 "$rc"
sleep 0.5
holding && no "assertion released after Ctrl+C" "still held" || ok "assertion released after Ctrl+C"

"$AWAKE" -q forever &
p=$!
sleep 1.5
kill -9 "$p"; wait "$p" 2>/dev/null
sleep 1.5
holding && no "assertion released after kill -9" "still held" || ok "assertion released after kill -9"

echo "background"
out=$("$AWAKE" -b 1m); has "-b starts" "in the background" "$out"
sleep 1
has "status sees session" "running in the background" "$("$AWAKE" status)"
holding && ok "background holds assertion" || no "background holds assertion" "not found"
out=$("$AWAKE" stop); has "stop" "stopped" "$out"
sleep 1
holding && no "assertion released after stop" "still held" || ok "assertion released after stop"
"$AWAKE" stop >/dev/null; eq "stop with nothing running exits 1" 1 "$?"
sleep 60 &
decoy=$!
echo "$decoy 0" >"${TMPDIR:-/tmp}/awake-$(id -u).state"
"$AWAKE" stop >/dev/null
eq "stop ignores a reused pid" 1 "$?"
kill -0 "$decoy" 2>/dev/null && ok "reused pid left alone" || no "reused pid left alone" "killed"
kill "$decoy" 2>/dev/null

echo
echo "$pass passed, $fail failed"
[ "$fail" = 0 ]
