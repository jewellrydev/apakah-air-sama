#!/usr/bin/env python3
"""make.fun entry: Apakah semua air sama? (one line, <=140 chars)."""

ENTRY = "Tidak: air galon Rp19 ribu di kos Budi bikin kopinya juara, air keran gratis bikin perutnya demo tiga hari \u2014 sama-sama bening, nasib beda."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
