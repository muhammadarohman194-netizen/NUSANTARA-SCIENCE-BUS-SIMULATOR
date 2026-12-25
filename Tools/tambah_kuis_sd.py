"""Tambah soal kelas 1-6 SD dan pilihan kelas di menu awal. Jalankan sekali."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "Prototype/bus_game.html"
BANK = ROOT / "Assets/_NUSANTARA_SCIENCE/Data/Science/QuizQuestions/basic_physics.json"

# (pelajaran, adegan, pertanyaan, jawaban benar, 3 jawaban salah, penjelasan)
SOAL = {
1: [
("Matematika", "Penumpang naik di halte", "Di bus ada 3 orang. Naik lagi 2 orang. Berapa orang sekarang?", "5", ["4", "6", "1"], "3 + 2 = 5."),
("Matematika", "Melihat roda bus", "Bentuk roda bus adalah...", "Lingkaran", ["Segitiga", "Persegi", "Bintang"], "Roda berbentuk lingkaran sehingga bisa berputar."),
("IPA", "Supir membunyikan klakson", "Kita mendengar klakson bus dengan...", "Telinga", ["Mata", "Hidung", "Lidah"], "Telinga adalah indra pendengaran."),
("IPA", "Supir melihat jalan", "Kita melihat rambu jalan dengan...", "Mata", ["Telinga", "Hidung", "Kulit"], "Mata adalah indra penglihatan."),
],
2: [
("Matematika", "Halte Cileunyi", "Di bus ada 25 orang. Turun 8 orang. Berapa yang masih di bus?", "17", ["18", "33", "13"], "25 - 8 = 17."),
("Matematika", "Menghitung roda", "Ada 3 bus, tiap bus punya 6 roda. Berapa jumlah roda?", "18", ["9", "12", "24"], "3 x 6 = 18."),
("IPA", "Bus mau berangkat", "Agar bus yang diam bisa bergerak, diperlukan...", "Dorongan atau tenaga", ["Warna cat", "Bunyi klakson", "Kaca yang bersih"], "Benda diam bisa bergerak jika diberi dorongan atau tarikan."),
("IPA", "Hujan di perjalanan", "Saat hujan, jalan menjadi...", "Licin", ["Panas", "Kering", "Empuk"], "Air membuat jalan licin, jadi bus harus pelan."),
],
3: [
("Matematika", "Membeli karcis", "Harga 1 karcis Rp5.000. Berapa harga 4 karcis?", "Rp20.000", ["Rp9.000", "Rp15.000", "Rp25.000"], "4 x 5.000 = 20.000."),
("Matematika", "Mengukur jarak", "2 kilometer sama dengan...", "2.000 meter", ["200 meter", "20 meter", "20.000 meter"], "1 kilometer = 1.000 meter."),
("IPA", "Mesin bus menyala", "Energi bus diesel berasal dari...", "Solar", ["Air hujan", "Pasir", "Kaca"], "Solar adalah bahan bakar yang menyimpan energi."),
("IPA", "Lampu bus menyala", "Lampu bus mengubah energi listrik menjadi...", "Cahaya", ["Air", "Tanah", "Angin"], "Lampu mengubah energi listrik menjadi cahaya dan sedikit panas."),
],
4: [
("Matematika", "Kursi bus", "Bus punya 12 baris dengan 4 kursi tiap baris. Berapa kursinya?", "48", ["16", "36", "44"], "12 x 4 = 48."),
("Matematika", "Jadwal bus", "Bus berangkat pukul 07.45 dan perjalanan 2 jam 30 menit. Pukul berapa tiba?", "10.15", ["09.75", "09.15", "10.45"], "07.45 + 2 jam = 09.45, ditambah 30 menit = 10.15."),
("IPA", "Bus mengerem", "Gaya antara ban dan jalan yang membantu bus berhenti disebut...", "Gaya gesek", ["Gaya magnet", "Gaya pegas", "Gaya listrik"], "Gaya gesek melawan gerak ban di atas jalan."),
("IPA", "Tanjakan Nagreg", "Gaya yang menarik bus ke bawah saat menanjak adalah...", "Gravitasi", ["Magnet", "Listrik", "Pegas"], "Gravitasi menarik semua benda ke arah pusat bumi."),
],
5: [
("Matematika", "Menghitung kecepatan", "Bus menempuh 120 km dalam 3 jam. Kecepatan rata-ratanya?", "40 km/jam", ["60 km/jam", "117 km/jam", "360 km/jam"], "120 dibagi 3 = 40 km/jam."),
("Matematika", "Isi bus", "Dari 40 kursi, 75% terisi. Berapa kursi terisi?", "30", ["35", "25", "75"], "75% x 40 = 30."),
("IPA", "Gas dari knalpot", "Pohon di tepi jalan membantu udara karena menyerap...", "Karbon dioksida", ["Oksigen", "Solar", "Besi"], "Saat fotosintesis, tumbuhan menyerap karbon dioksida dan melepas oksigen."),
("IPA", "Klakson dan telinga", "Bunyi klakson sampai ke telinga melalui...", "Udara yang bergetar", ["Ruang hampa", "Cahaya lampu", "Gaya gravitasi"], "Bunyi merambat melalui medium, misalnya udara."),
],
6: [
("Matematika", "Membaca peta", "Skala peta 1 : 100.000. Jarak di peta 5 cm sama dengan...", "5 km", ["50 km", "500 m", "0,5 km"], "5 x 100.000 = 500.000 cm = 5 km."),
("Matematika", "Keliling roda", "Roda berdiameter 1 m. Kelilingnya kira-kira... (pi = 3,14)", "3,14 m", ["1 m", "6,28 m", "0,79 m"], "Keliling = pi x diameter = 3,14 m."),
("IPA", "Kelistrikan bus", "Jika satu lampu pada rangkaian paralel putus, lampu lainnya...", "Tetap menyala", ["Ikut padam", "Meledak", "Berubah warna"], "Pada rangkaian paralel, tiap lampu punya jalur arus sendiri."),
("IPA", "Perjalanan malam", "Siang dan malam terjadi karena...", "Rotasi bumi", ["Revolusi bulan", "Awan bergerak", "Matahari padam"], "Bumi berputar pada porosnya, sehingga sisi yang menghadap matahari bergantian."),
],
}


def susun(kelas, n, isi):
    pelajaran, adegan, tanya, benar, salah, jelas = isi
    opsi = list(salah)
    posisi = (kelas + n) % 4
    opsi.insert(posisi, benar)
    return {"id": f"SD{kelas}-{n + 1}", "kelas": kelas, "topic": pelajaran, "difficulty": 1,
            "scenario": f"Kelas {kelas} - {adegan}", "question": tanya,
            "options": [{"id": k, "text": t} for k, t in zip("ABCD", opsi)],
            "correctOptionId": "ABCD"[posisi], "explanation": jelas, "offlineAvailable": True}


def ganti(teks, lama, baru):
    assert teks.count(lama) == 1, "Struktur bus_game.html tidak dikenali: " + lama
    return teks.replace(lama, baru, 1)


data = json.loads(BANK.read_text(encoding="utf-8"))
ada = {q["id"] for q in data["questions"]}
baru = [susun(k, n, isi) for k, daftar in SOAL.items() for n, isi in enumerate(daftar)]
data["questions"] += [q for q in baru if q["id"] not in ada]

html = GAME.read_text(encoding="utf-8")
if 'id="kelas"' not in html:
    pilihan = "".join(f'<option value="{k}">Kelas {k} SD</option>' for k in range(1, 7))
    html = ganti(html, '  <button id="mulaiBtn"',
                 '  <p><label for="kelas">Pilih kelas: </label><select id="kelas" style="font-size:16px;padding:8px">'
                 + pilihan + '</select></p>\n  <button id="mulaiBtn"')
    html = ganti(html, '// menu awal\n', '''// menu awal
const pilihanKelas = document.getElementById("kelas");
try { pilihanKelas.value = localStorage.getItem("kelas") || "1"; } catch (e) {}
// 1 soal acak sesuai kelas, tidak sama dengan permainan sebelumnya
function pilihSoalKelas() {
  const kelas = Number(pilihanKelas.value);
  let lalu = null;
  try { lalu = localStorage.getItem("kuisLalu"); localStorage.setItem("kelas", kelas); } catch (e) {}
  const sisa = daftarSoal.filter(q => q.kelas === kelas && q.id !== lalu);
  if (!sisa.length) return;
  CHECKPOINTS[0].id = sisa[Math.floor(Math.random() * sisa.length)].id;
  try { localStorage.setItem("kuisLalu", CHECKPOINTS[0].id); } catch (e) {}
}
''')
    html = ganti(html, '  menu.hidden = true;\n', '  pilihSoalKelas();\n  menu.hidden = true;\n')
    GAME.write_text(html, encoding="utf-8")

BANK.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("Selesai. Total soal:", len(data["questions"]))
