# NUSANTARA SCIENCE BUS SIMULATOR
# VEHICLE PHYSICS SPECIFICATION

## Tujuan
Membangun simulasi bus dengan perilaku kendaraan yang realistis.

## Kendaraan pertama
Kategori: Bus AKAP
Konfigurasi: Bus bermesin belakang
Penggerak: Roda belakang
Transmisi: Manual dan otomatis (tahap lanjutan)

## Sistem fisika utama

1. RigidBody
   - Massa kendaraan
   - Pusat gravitasi
   - Inersia rotasi
   - Gaya dan percepatan

2. Wheel and Tire
   - Radius roda
   - Traksi ban
   - Gesekan longitudinal
   - Gesekan lateral
   - Slip roda

3. Suspension
   - Spring stiffness
   - Damping
   - Suspension travel
   - Distribusi beban

4. Engine and Drivetrain
   - Kurva torsi mesin
   - RPM
   - Gear ratio
   - Final drive
   - Efisiensi transmisi

5. Braking
   - Rem servis
   - Rem parkir
   - Engine braking
   - Retarder (tahap lanjutan)
   - ABS (tahap lanjutan)

6. Vehicle Stability
   - Body roll
   - Pitch
   - Yaw
   - Weight transfer
   - Risiko terguling

## Kondisi pengujian

- Jalan datar
- Jalan menanjak
- Jalan menurun
- Tikungan
- Jalan basah
- Jalan berlubang
- Bus kosong
- Bus bermuatan

## Prinsip pengembangan

- Parameter fisika harus dapat dikonfigurasi.
- Data eksperimen sains harus memakai parameter simulasi.
- Jangan menggunakan animasi palsu untuk menggantikan hasil fisika.
- Setiap model sederhana harus menjelaskan asumsi dan batasannya.
- Semua nilai kendaraan harus diuji sebelum dianggap realistis.

## Status
Rancangan awal. Belum diimplementasikan dalam Unity.
