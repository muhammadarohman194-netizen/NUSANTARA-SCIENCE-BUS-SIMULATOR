"""Science Quiz Gate versi terminal (offline, tanpa library tambahan)."""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOAL = ROOT / "Assets/_NUSANTARA_SCIENCE/Data/Science/QuizQuestions/basic_physics.json"
PROGRES = Path.home() / ".nsbs_progress.json"


def baca_progres():
    try:
        return set(json.loads(PROGRES.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError):
        return set()


def simpan_progres(selesai):
    PROGRES.write_text(json.dumps(sorted(selesai)), encoding="utf-8")


def tanya(q):
    teks_benar = next(o["text"] for o in q["options"] if o["id"] == q["correctOptionId"])
    while True:
        acak = [o["text"] for o in q["options"]]
        random.shuffle(acak)
        pilihan = dict(zip("ABCD", acak))
        benar = next(k for k, t in pilihan.items() if t == teks_benar)
        print(f"\n[{q['id']}] {q['scenario']}")
        print(q["question"])
        for kunci, teks in pilihan.items():
            print(f"  {kunci}. {teks}")

        jawab = input("Jawaban (Q = keluar): ").strip().upper()
        if jawab == "Q":
            return False
        if jawab not in pilihan:
            print("Pilihan tidak ada, coba lagi.")
            continue

        if jawab == benar:
            print("\nBenar! Checkpoint terbuka.")
        else:
            print(f"\nBelum tepat. Jawaban benar: {benar}. {pilihan[benar]}")
        print("Penjelasan:", q["explanation"])

        if jawab == benar:
            return True
        input("Tekan Enter untuk mencoba lagi...")


def main():
    soal = json.loads(SOAL.read_text(encoding="utf-8"))["questions"]
    selesai = baca_progres()

    for nomor, q in enumerate(soal, 1):
        if q["id"] in selesai:
            continue
        print(f"\n=== CHECKPOINT {nomor}/{len(soal)} ===")
        if not tanya(q):
            print("Progres tersimpan. Sampai jumpa!")
            return
        selesai.add(q["id"])
        simpan_progres(selesai)

    print("\nSemua checkpoint sudah terbuka.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nKeluar. Checkpoint yang sudah terbuka tetap tersimpan.")
