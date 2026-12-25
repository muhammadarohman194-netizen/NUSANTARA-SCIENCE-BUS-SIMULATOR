"""Ganti kuis tanjakan dengan soal baru yang bergantian tiap main. Jalankan sekali."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "Prototype/bus_game.html"
BANK = ROOT / "Assets/_NUSANTARA_SCIENCE/Data/Science/QuizQuestions/basic_physics.json"
ADEGAN = "Bus menanjak di Nagreg"


def soal(i, topik, tanya, pilihan, benar, penjelasan):
    return {"id": i, "topic": topik, "difficulty": 1, "scenario": ADEGAN, "question": tanya,
            "options": [{"id": k, "text": t} for k, t in zip("ABCD", pilihan)],
            "correctOptionId": benar, "explanation": penjelasan, "offlineAvailable": True}


BARU = [
    soal("PHY007", "Gravity", "Mengapa bus terasa lebih berat saat menanjak?",
         ["Massa bus bertambah di tanjakan", "Sebagian gaya gravitasi menarik bus ke bawah lereng",
          "Udara di tanjakan menahan seluruh bus", "Roda bus mengecil saat menanjak"], "B",
         "Massa bus tetap. Di lereng, sebagian gaya gravitasi bekerja sejajar jalan dan melawan arah gerak naik."),
    soal("PHY008", "Energy", "Saat bus naik ke tempat yang lebih tinggi, energi apa yang bertambah?",
         ["Energi potensial gravitasi", "Energi bunyi klakson",
          "Energi cahaya lampu bus", "Energi pegas pada kursi"], "A",
         "Energi potensial gravitasi = massa x gravitasi x ketinggian. Makin tinggi bus, makin besar energinya."),
    soal("PHY009", "Power", "Dengan tenaga mesin yang sama, apa akibatnya jika tanjakan makin curam?",
         ["Kecepatan maksimum bus naik", "Kecepatan bus tidak terpengaruh",
          "Kecepatan yang bisa dicapai berkurang", "Bahan bakar tidak terpakai"], "C",
         "Daya = gaya x kecepatan. Tanjakan curam butuh gaya lebih besar, jadi dengan daya sama kecepatannya lebih rendah."),
    soal("PHY010", "Friction", "Gaya apa yang membuat roda penggerak bisa mendorong bus naik tanpa selip?",
         ["Gaya magnet jalan", "Gaya gesek antara ban dan jalan",
          "Gaya angkat udara", "Gaya pegas klakson"], "B",
         "Ban mendorong jalan ke belakang, dan gaya gesek dari jalan mendorong bus ke depan."),
]

data = json.loads(BANK.read_text(encoding="utf-8"))
ada = {q["id"] for q in data["questions"]}
data["questions"] += [q for q in BARU if q["id"] not in ada]

html = GAME.read_text(encoding="utf-8")
if "pilihKuis" not in html:
    lama = 'id: "PHY006", label: "Tanjakan 6%"'
    assert lama in html and "const CHECKPOINTS = [" in html, "Struktur bus_game.html tidak dikenali"
    fungsi = '''// pilih soal tanjakan acak, tidak sama dengan permainan sebelumnya
function pilihKuis() {
  const semua = ["PHY007", "PHY008", "PHY009", "PHY010"];
  let lalu = null;
  try { lalu = localStorage.getItem("kuisLalu"); } catch (e) {}
  const sisa = semua.filter(i => i !== lalu);
  const pilih = sisa[Math.floor(Math.random() * sisa.length)];
  try { localStorage.setItem("kuisLalu", pilih); } catch (e) {}
  return pilih;
}
const CHECKPOINTS = ['''
    html = html.replace("const CHECKPOINTS = [", fungsi, 1).replace(lama, 'id: pilihKuis(), label: "Tanjakan 6%"', 1)
    GAME.write_text(html, encoding="utf-8")

BANK.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("Selesai. Total soal:", len(data["questions"]))
