# NUSANTARA SCIENCE BUS SIMULATOR
# VEHICLE PHYSICS MATHEMATICAL MODEL

## 1. Tujuan

Membuat model matematika untuk simulasi kendaraan bus.
Model ini menjadi dasar implementasi C# di Unity.

## 2. Konstanta dasar

- Gravitasi bumi: g = 9.80665 m/s^2
- Massa: kilogram (kg)
- Kecepatan: meter per detik (m/s)
- Gaya: Newton (N)
- Torsi: Newton meter (Nm)
- Sudut: radian untuk perhitungan

## 3. Gaya mesin dan transmisi

Torsi roda:

T_wheel = T_engine * gear_ratio * final_drive * efficiency

Gaya dorong roda:

F_drive = T_wheel / wheel_radius

Keterangan:
- T_engine = torsi mesin (Nm)
- gear_ratio = rasio gigi
- final_drive = rasio gardan
- efficiency = efisiensi transmisi
- wheel_radius = radius roda (m)

Gaya dorong dibatasi oleh kemampuan traksi ban.

## 4. Gaya gravitasi pada lereng

Gaya sejajar lereng:

F_grade = mass * g * sin(slope_angle)

Gaya normal ideal pada permukaan datar atau lereng:

N = mass * g * cos(slope_angle)

Tanda gaya harus mengikuti arah gerak kendaraan.

## 5. Hambatan kendaraan

Hambatan gulir pendekatan:

F_rolling = Crr * mass * g * cos(slope_angle)

Hambatan udara:

F_aero = 0.5 * air_density * Cd * frontal_area * speed^2

Parameter:
- Crr = koefisien hambatan gulir
- air_density = massa jenis udara (kg/m^3)
- Cd = koefisien hambatan aerodinamika
- frontal_area = luas frontal kendaraan (m^2)

## 6. Percepatan kendaraan

Gaya total sepanjang arah jalan:

F_net = F_drive - F_brake - F_rolling
        - F_aero - F_grade

Percepatan:

acceleration = F_net / effective_mass

Catatan:
Effective mass dapat memasukkan efek inersia rotasi roda
dan komponen drivetrain jika model membutuhkannya.

## 7. Energi kinetik dan pengereman

Energi kinetik:

E_kinetic = 0.5 * mass * speed^2

Gaya pengereman aktual tidak boleh melebihi batas
traksi ban terhadap permukaan jalan.

Pendekatan batas gaya longitudinal:

F_brake_max <= friction_coefficient * normal_force

Model lanjutan harus memperhitungkan distribusi gaya rem
antarporos, perubahan beban, ABS, dan temperatur rem.

## 8. Suspensi

Model pegas dan peredam:

F_suspension = -spring_stiffness * displacement
               - damping_coefficient * relative_velocity

Keterangan:
- spring_stiffness dalam N/m
- damping_coefficient dalam Ns/m
- displacement dalam meter
- relative_velocity dalam m/s

Model awal ini adalah pendekatan linear.
Air suspension memerlukan model tekanan dan karakteristik
pegas udara pada tahap lanjutan.

## 9. Gaya menikung

Percepatan lateral:

a_lateral = speed^2 / turn_radius

Gaya lateral yang dibutuhkan:

F_lateral = mass * speed^2 / turn_radius

Gaya tersebut harus dibandingkan dengan kemampuan
gesekan lateral ban.

Model lanjutan harus memperhitungkan:
- Tire slip angle
- Load sensitivity
- Distribusi beban
- Body roll
- Risiko terguling

## 10. Distribusi beban dan stabilitas

Perhitungan harus memperhatikan:
- Posisi pusat gravitasi
- Massa penumpang dan bagasi
- Beban tiap poros
- Perpindahan beban saat pengereman
- Perpindahan beban saat menikung
- Tinggi pusat gravitasi

Jangan mengasumsikan distribusi beban merata tanpa
data atau konfigurasi yang mendukung.

## 11. Konfigurasi 6x2

6x2 berarti tiga poros dengan satu poros penggerak.
Posisi poros penggerak, poros kemudi, dan poros tambahan
harus ditentukan berdasarkan konfigurasi sasis yang dipilih.

Jangan menganggap semua enam roda digerakkan.

## 12. Prinsip validasi

- Gunakan satuan SI secara konsisten.
- Bandingkan hasil model dengan perhitungan analitis.
- Uji kendaraan kosong dan bermuatan.
- Uji jalan datar, tanjakan, dan turunan.
- Uji pengereman pada permukaan berbeda.
- Uji menikung pada beberapa kecepatan.
- Dokumentasikan asumsi dan sumber setiap parameter.

## Status

MODEL MATEMATIKA AWAL.
Belum diimplementasikan atau divalidasi dalam Unity.
