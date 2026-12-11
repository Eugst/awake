# awake

Keep your laptop awake. One small shell script on top of the OS power API
(`caffeinate` on macOS, `systemd-inhibit` on Linux).

- no cursor jiggling, no fake key presses, nothing touches your input
- no permissions, no Python, no dependencies
- the sleep lock is released the moment `awake` exits, even on `kill -9`

[![CI](https://github.com/Eugst/awake/actions/workflows/ci.yml/badge.svg)](https://github.com/Eugst/awake/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Install

```bash
brew install eugst/awake/awake
```

Without Homebrew, it's a single file:

```bash
curl -fsSL https://raw.githubusercontent.com/Eugst/awake/main/awake -o /usr/local/bin/awake
chmod +x /usr/local/bin/awake
```

## Usage

```bash
awake                  # 8 hours (default)
awake 2h               # 2 hours
awake 45               # 45 minutes (plain number = minutes)
awake 1h30m            # also 1.5h, 90m, 30s
awake forever          # until Ctrl+C
awake -b 3h            # in the background, terminal can be closed
awake status           # what's running, which sleep locks are held
awake stop             # stop the background session
awake -- make build    # while a command runs (exit code is passed through)
awake -w 4242          # until process 4242 exits
awake -s 2h            # keep the system awake, let the display sleep
awake -a               # also stay "active" in Slack/Teams (see below)
```

```text
$ awake 2h
awake: keeping system + display awake for 2h 0m 0s, until 17:30
awake: 1h 59m 58s left (until 17:30)  · Ctrl+C to stop
```

## Staying "active" in Slack / Teams (`-a`)

Keeping the Mac awake doesn't stop chat apps from marking you "away":
they read the input idle timer, and only real input resets it.

With `-a`, once you've been idle for a whole interval (`-t`, default 60s),
`awake` nudges the pointer 1px and back. While you're working it does
nothing, so it never gets in your way.

On macOS this needs Accessibility access for your terminal app
(System Settings → Privacy & Security → Accessibility). `awake -a` asks
the first time. Everything else works without it.

## Notes

- **Lid closed:** macOS sleeps a closed MacBook unless it's on power with an
  external display attached. No app can override that without root.
- **On battery,** idle sleep is still prevented; only the extra "block all
  system sleep" lock (`caffeinate -s`) is AC-only.

## Development

```bash
./tests/test.sh
```

Releases are cut by release-please from conventional commits. A release
updates the Homebrew tap ([Eugst/homebrew-awake](https://github.com/Eugst/homebrew-awake))
when the `HOMEBREW_TAP_TOKEN` secret is set.

## License

MIT
