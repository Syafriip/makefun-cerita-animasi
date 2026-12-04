#!/usr/bin/env python3
"""make.fun entry: Cerita Pendek Terbaik untuk Animasi AI

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no clock, no randomness.
"""
import os

# The scored artifact: a complete tiny story, written to be animated shot by shot.
LINE = "Setiap malam pukul tujuh, Sinta, 9 tahun, menaiki tangga mercusuar tua di kampungnya dan menyalakan lampu raksasa itu sendirian, karena penjaganya — kakeknya — sudah tiga bulan terbaring sakit. Ia tidak tahu kode kapal; ia hanya memutar lampunya tiga kali ke kiri, seperti diajarkan kakek: artinya 'pulanglah, ada yang menunggu.' Suatu malam badai, sebuah perahu nelayan kecil yang tersesat mengikuti putaran aneh itu sampai ke dermaga — di dalamnya ayah Sinta, yang hilang di laut sejak musim lalu, berdiri menggigil sambil memeluk jaring kosong. Kakek tersenyum dari pintu mercusuar dan berbisik, 'Lampu tidak mencari kapal yang besar; ia mencari yang tersesat.' Malam berikutnya, dua lampu menyala di mercusuar itu: satu diputar Sinta, satu dipegang ayahnya."
LIMIT = 1000


def main() -> None:
    text = LINE.strip()
    assert 0 < len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
