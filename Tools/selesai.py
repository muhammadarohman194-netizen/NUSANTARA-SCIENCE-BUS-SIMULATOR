"""Tandai tugas roadmap selesai, perbarui progres, lalu commit dan push.

  python Tools/selesai.py            lihat tugas berikutnya
  python Tools/selesai.py 3.1        tandai 3.1 selesai dan naikkan ke GitHub
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROADMAP = ROOT / "ROADMAP.md"
TUGAS = re.compile(r"^- \[([ x])\] (\d+\.\d+) (.+)$", re.M)


def perbarui(teks):
    semua = TUGAS.findall(teks)
    beres = sum(s == "x" for s, _, _ in semua)
    persen = beres * 100 // len(semua)
    batang = "█" * (persen // 5) + "░" * (20 - persen // 5)
    blok = f"<!-- progres:mulai -->\n**Progres: {batang} {persen}% ({beres}/{len(semua)} tugas)**\n<!-- progres:akhir -->"
    return re.sub(r"<!-- progres:mulai -->.*?<!-- progres:akhir -->", lambda m: blok, teks, flags=re.S)


def git(*arg):
    subprocess.run(["git", *arg], cwd=ROOT, check=True)


def main():
    teks = ROADMAP.read_text(encoding="utf-8")
    daftar = {n: (s, j) for s, n, j in TUGAS.findall(teks)}

    if len(sys.argv) < 2:
        ROADMAP.write_text(perbarui(teks), encoding="utf-8")
        print("Tugas berikutnya:")
        for n, (s, j) in [i for i in daftar.items() if i[1][0] == " "][:5]:
            print(f"  {n}  {j}")
        return

    nomor = sys.argv[1]
    if nomor not in daftar:
        sys.exit(f"Nomor {nomor} tidak ada di ROADMAP.md")
    status, judul = daftar[nomor]
    if status == "x":
        sys.exit(f"{nomor} sudah ditandai selesai.")

    teks = teks.replace(f"- [ ] {nomor} {judul}", f"- [x] {nomor} {judul}", 1)
    ROADMAP.write_text(perbarui(teks), encoding="utf-8")
    print(f"Selesai: {nomor} {judul}")

    git("add", "-A")
    git("status", "--short")
    if input("Naikkan file di atas ke GitHub? (y/n) ").strip().lower() != "y":
        print("Belum di-push. ROADMAP.md sudah diperbarui di HP.")
        return
    git("commit", "-m", f"roadmap: selesai {nomor} {judul}")
    git("push")


if __name__ == "__main__":
    main()
