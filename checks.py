"""Validator mandiri untuk logika pembersih daftar email.

Modul ini mensimulasikan perilaku formula spreadsheet yang membersihkan
daftar email mentah: membuang entri tanpa tanda @, memangkas spasi,
menurunkan huruf, menjaga urutan kemunculan pertama untuk entri unik,
menggabungkan hasil dengan koma, dan memakai teks cadangan bila kosong.
Hanya pustaka standar Python yang dipakai dan hasilnya deterministik.
"""

FALLBACK = "No valid emails"


def clean_emails(raw):
    """Bersihkan daftar email mentah menjadi satu string rapi."""
    seen = set()
    kept = []
    for piece in raw:
        candidate = piece.strip().lower()
        if "@" not in candidate:
            continue
        if candidate in seen:
            continue
        seen.add(candidate)
        kept.append(candidate)
    if not kept:
        return FALLBACK
    return ",".join(kept)


CASES = [
    # Kasus dasar: dua email valid dipertahankan berurutan.
    (["ana@example.com", "budi@example.org"], "ana@example.com,budi@example.org"),
    # Spasi di tepi dipangkas dan huruf besar diturunkan.
    (["  Ana@Example.COM ", "\tBUDI@example.org"], "ana@example.com,budi@example.org"),
    # Duplikat setelah normalisasi dibuang, urutan pertama menang.
    (
        ["sari@mail.id", "SARI@mail.id", " sari@MAIL.id ", "tito@mail.id"],
        "sari@mail.id,tito@mail.id",
    ),
    # Entri tanpa tanda @ dibuang seluruhnya.
    (["bukan-email", "valid@mail.id", "juga bukan", ""], "valid@mail.id"),
    # Daftar kosong menghasilkan teks cadangan.
    ([], FALLBACK),
    # Semua entri tidak valid juga menghasilkan teks cadangan.
    (["tanpa-at", "   ", "kosong"], FALLBACK),
    # Duplikat yang tersebar tetap menyisakan kemunculan pertama saja.
    (
        ["x@mail.id", "y@mail.id", "x@mail.id", "z@mail.id", "y@mail.id"],
        "x@mail.id,y@mail.id,z@mail.id",
    ),
    # Satu email valid di tengah sampah tetap lolos sendirian.
    (["sampah", "  Satu@Mail.ID ", "sampah lain"], "satu@mail.id"),
]


def run_checks():
    """Jalankan semua kasus uji dan kembalikan jumlah yang lolos."""
    passed = 0
    for index, (raw, expected) in enumerate(CASES, start=1):
        result = clean_emails(raw)
        assert result == expected, (
            f"kasus {index} gagal: masukan={raw!r} "
            f"hasil={result!r} diharapkan={expected!r}"
        )
        passed += 1
    return passed


if __name__ == "__main__":
    total = run_checks()
    print(f"checks.py: {total}/{len(CASES)} kasus lolos")
