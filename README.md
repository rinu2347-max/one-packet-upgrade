[![make.fun](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/rinu2347-max/one-packet-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/rinu2347-max/one-packet-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

# One Packet, One Genius Upgrade

Entry for the make.fun bounty
[u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040).

## The entry

> One peanut packet upgraded my desk drawer into a snack bar, a bribe fund, and an emergency meeting exit strategy.

One line, 113 characters (limit: 120). Stored verbatim in `entry.txt`.

## Why it works

- **Tiny input, huge upgrade:** the brief asks for one packet doing genius
  work, so the joke is the gap between a single peanut packet and the three
  institutions it supposedly creates.
- **Rule of three with escalation:** snack bar (innocent), bribe fund
  (shady), emergency meeting exit strategy (pure office survival). Each item
  is less respectable than the last, so the line keeps getting funnier.
- **Concrete setting:** a desk drawer is instantly visual — everyone knows
  the drawer, and everyone knows what is really in it.
- **Clean landing:** "exit strategy" is corporate-speak applied to fleeing a
  meeting with peanuts, and nothing after it dilutes the punch.
- **No wasted words:** at 113 of 120 characters, every word either sets the
  scene or raises the stakes; there is no setup clause to skip.

## Candidates that were cut

- "One peanut packet turned my desk drawer into a five-star restaurant." —
  one upgrade only; the escalation is where the laugh lives.
- "My peanut packet is now my salary, my savings, and my retirement plan." —
  relatable, but the drawer scene disappears and it reads as pure complaint.
- "One packet of peanuts and suddenly I run the office black market." —
  funny, but "black market" is a single beat with nowhere to escalate.
- "A single peanut packet upgraded my lunch, my mood, and my whole career." —
  too sincere; "career" promises more than peanuts can deliver.
- Longer variants naming coworkers who could be bribed — specific names
  slowed the line down and pushed it over the 120-character cap.

## Run it

```bash
python3 main.py
```

`main.py` validates `entry.txt` (exactly one non-empty line, max 120
characters, valid UTF-8), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), then reads the output back and checks it
matches byte-for-byte.

To write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
diff entry.txt /tmp/out/entry.txt
```

## Verifikasi konkret

Jalankan persis ini dari root repo, lalu cocokkan outputnya:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/one-packet-test python3 main.py
# OK (113/120 chars): One peanut packet upgraded my desk drawer into a snack bar, a bribe fund, and an emergency meeting exit strategy.
# written to /tmp/one-packet-test/entry.txt

diff entry.txt /tmp/one-packet-test/entry.txt && echo IDENTIK
# IDENTIK  (diff kosong = output byte-for-byte sama dengan entry.txt)

wc -c entry.txt /tmp/one-packet-test/entry.txt
# 114 entry.txt   (113 karakter + 1 newline)
# 114 /tmp/one-packet-test/entry.txt
```

Cek manual yang harus lolos:

1. `entry.txt` berisi tepat satu baris non-kosong, 113 karakter (batas 120),
   diakhiri satu newline.
2. Output di `$MAKEFUN_OUTPUT_DIR/entry.txt` identik byte-for-byte
   (`diff` kosong), bukan hanya mirip secara visual.
3. Exit code `0` dan baris pertama output diawali `OK (113/120 chars):`.
4. Entry tidak mengandung emoji, URL/link, tab, atau karakter kontrol —
   `main.py` menolaknya dengan pesan error spesifik (lihat Troubleshooting).

Kalau salah satu cek di atas gagal, entry belum siap submit.

## Troubleshooting

- **`entry.txt must contain exactly one line`** — remove extra line breaks;
  a single trailing newline is fine.
- **`entry is N characters, max is 120`** — shorten the line; the count
  includes spaces and punctuation.
- **`Permission denied` writing to `/output`** — set `MAKEFUN_OUTPUT_DIR`
  to a writable directory (see above).
- **Readback mismatch** — the output file changed between write and read;
  re-run, and check nothing else is writing to the same path.

## License

MIT — see `LICENSE`.
