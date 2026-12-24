# ENGINE AND TRANSMISSION MODEL

## Tujuan
Memodelkan hubungan mesin diesel, transmisi, gardan,
roda, dan gaya dorong bus.

## Torsi roda

T_wheel = T_engine * gear_ratio * final_drive * efficiency

## Gaya dorong roda

F_drive = T_wheel / wheel_radius

## Kecepatan teoritis

wheel_RPM = engine_RPM / (gear_ratio * final_drive)

vehicle_speed = wheel_RPM * wheel_circumference

## Interpolasi kurva torsi

Torsi mesin di antara dua titik kurva dihitung
menggunakan interpolasi linear.

## Batas fisika

Gaya dorong aktual dibatasi kemampuan traksi ban.

F_drive_actual <= tire_traction_limit

## Kebutuhan gaya saat menanjak

F_required =
F_grade + F_rolling + F_aero

## Pengembangan berikutnya

- Engine inertia
- Throttle response
- Turbo response
- Clutch
- Gear shifting
- Engine braking
- Tire slip
- Differential
- Drivetrain losses

## Status

Prototype mathematical model.
Belum divalidasi dengan data mesin pabrikan.
