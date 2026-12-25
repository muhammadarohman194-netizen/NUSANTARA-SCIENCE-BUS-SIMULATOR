# NUSANTARA SCIENCE BUS SIMULATOR — ROADMAP

Simulator bus Indonesia untuk bermain sambil belajar sains.

&lt;!-- progres:mulai --&gt;
**Progres: ██████░░░░░░░░░░░░░░ 32% (14/43 tugas)**
&lt;!-- progres:akhir --&gt;

Tandai tugas selesai dengan `python Tools/selesai.py <nomor>`, satu per satu.
Lama tiap tahap adalah perkiraan kasar untuk 1–2 jam kerja per hari.

## Tahap 1 — Fondasi (HP)
- [x] 1.1 Dokumentasi fisika dan desain awal
- [x] 1.2 Data awal bus dan mesin diesel (JSON)
- [x] 1.3 Kalkulator powertrain (Python)
- [x] 1.4 Bank soal sains dan kuis terminal

## Tahap 2 — Prototipe web 2D (HP)
- [x] 2.1 Bus jalan dengan 1 kuis
- [x] 2.2 Gas, rem, dan transmisi otomatis
- [x] 2.3 Tanjakan dan kuis sesuai situasi
- [x] 2.4 Pemandangan Indonesia, rute Bandung–Garut
- [x] 2.5 Online (GitHub Pages), bisa dipasang dan offline
- [x] 2.6 Halte, penumpang, dan skor

## Tahap 3 — Matangkan prototipe (HP, ±1–2 bulan)
- [x] 3.1 Layar menu awal: mulai, suara, cara main
- [x] 3.2 Simpan skor terbaik di HP
- [x] 3.3 Bank soal 30 pertanyaan, sudah dicek kebenarannya
- [ ] 3.4 Dicoba minimal 5 orang, catat masukannya
- [ ] 3.5 Perbaiki masalah dari masukan tersebut
- [x] 3.6 Rancangan rute dan bus pertama untuk versi 3D

## PINDAH KE LAPTOP — setelah Tahap 3 selesai
Termux tidak bisa menjalankan Unity Editor. Mulai dari sini perlu laptop.
- Syarat Unity 6: Windows 10 (21H1) atau lebih baru, GPU DX10+, RAM disarankan minimal 8 GB
- Saran nyaman: RAM 16 GB, SSD, sisa ruang 50 GB
- Belum punya laptop? Lanjutkan menambah rute dan soal di prototipe web.

## Tahap 4 — Persiapan Unity (laptop, ±2–4 minggu)
- [ ] 4.1 Pasang Unity Hub, Unity 6 LTS, dan modul Android
- [ ] 4.2 Clone repo dan buat proyek Unity
- [ ] 4.3 Selesaikan tutorial dasar Unity dan C#
- [ ] 4.4 Uji build APK kosong di HP

## Tahap 5 — Bus 3D pertama (laptop, ±2–4 bulan)
- [ ] 5.1 Bus sederhana dengan Rigidbody dan WheelCollider
- [ ] 5.2 Mesin, gigi, dan rem dari data JSON
- [ ] 5.3 Kontrol sentuh di HP
- [ ] 5.4 Kamera luar dan kamera supir
- [ ] 5.5 Jalan uji: datar, tanjakan, tikungan

## Tahap 6 — Versi bisa dimainkan (laptop, ±3–6 bulan)
- [ ] 6.1 Satu rute 3D pendek dengan halte
- [ ] 6.2 Kuis checkpoint di dalam game
- [ ] 6.3 Model bus dan lingkungan (cek lisensi aset)
- [ ] 6.4 Lancar di HP kelas menengah
- [ ] 6.5 Rilis APK uji coba ke teman
- [ ] 6.6 Peta rute asli, tiap ruas jalan punya persoalan sendiri

## Tahap 7 — Mobil Balap & Bengkel Modifikasi (setelah Tahap 6)
- [ ] 7.1 Pilihan ganti kendaraan (bus & mobil balap) dari data JSON
- [ ] 7.2 Fisika mobil balap (bobot ringan, torsi, downforce, cengkeraman ban)
- [ ] 7.3 Sistem bengkel & koin/poin dari hasil kuis dan perjalanan
- [ ] 7.4 Modifikasi performa: mesin/turbo, rasio gigi, rem, ban, suspensi
- [ ] 7.5 Modifikasi tampilan: warna cat, velg, spoiler, lampu, stiker
- [ ] 7.6 Simpan setelan garasi & uji coba perbedaan performa di jalan/lintasan

## Tahap 8 — Misi Internasional & Jenjang SMP–Universitas
- [ ] 8.1 Buka misi Internasional setelah rute Sabang–Merauke tuntas
- [ ] 8.2 Peta dunia interaktif & rute Asia (jenjang SMP)
- [ ] 8.3 Rute Eropa & pegunungan Alpen (jenjang SMA)
- [ ] 8.4 Rute Amerika & sirkuit global (jenjang Universitas)
- [ ] 8.5 Bank soal bertingkat SMP, SMA, dan Universitas (JSON)
- [ ] 8.6 Sistem gelar/piala global & progres simpan otomatis

## Nanti (setelah Tahap 8)
Tidak dihitung dalam progres: karier, rute tambahan, Windows, Play Store,
dan multiplayer online (butuh server, biaya, dan paling sulit).
