import math

MASS = 15000
G = 9.80665

WHEEL_RADIUS = 0.5
FINAL_DRIVE = 4.5
EFFICIENCY = 0.90

IDLE_RPM = 600
MAX_RPM = 2200

ROLLING_COEFFICIENT = 0.012
AIR_DENSITY = 1.225
DRAG_COEFFICIENT = 0.60
FRONTAL_AREA = 8.0

# Asumsi eksperimen, bukan data kendaraan nyata.
DRIVEN_AXLE_LOAD_FRACTION = 0.40
TIRE_FRICTION = 0.60

GEARS = [8.0, 5.0, 3.2, 2.2, 1.6, 1.2]

TORQUE_CURVE = [
    (600, 500), (800, 800), (1000, 1000),
    (1200, 1150), (1400, 1200),
    (1600, 1150), (1800, 1050),
    (2000, 900), (2200, 700)
]


def torque_at(rpm):
    for i in range(len(TORQUE_CURVE) - 1):
        r1, t1 = TORQUE_CURVE[i]
        r2, t2 = TORQUE_CURVE[i + 1]

        if r1 <= rpm <= r2:
            ratio = (rpm - r1) / (r2 - r1)
            return t1 + ratio * (t2 - t1)

    return None


def main():
    grade = float(input("Kemiringan jalan (%): "))
    speed_kmh = float(input("Kecepatan bus (km/jam): "))

    angle = math.atan(grade / 100)
    speed = speed_kmh / 3.6

    normal = MASS * G * math.cos(angle)

    grade_force = MASS * G * math.sin(angle)
    rolling = ROLLING_COEFFICIENT * normal

    aero = (
        0.5 * AIR_DENSITY *
        DRAG_COEFFICIENT * FRONTAL_AREA * speed**2
    )

    required = grade_force + rolling + aero

    driven_normal = normal * DRIVEN_AXLE_LOAD_FRACTION
    traction_limit = TIRE_FRICTION * driven_normal

    print("\n=== KEBUTUHAN GAYA ===")
    print(f"Gaya tanjakan     : {grade_force:.0f} N")
    print(f"Hambatan gulir    : {rolling:.0f} N")
    print(f"Hambatan udara    : {aero:.0f} N")
    print(f"Total kebutuhan   : {required:.0f} N")
    print(f"Batas traksi      : {traction_limit:.0f} N")

    print("\n=== ANALISIS TRANSMISI ===")

    for i, gear in enumerate(GEARS, start=1):
        wheel_rpm = speed / (2 * math.pi * WHEEL_RADIUS) * 60
        engine_rpm = wheel_rpm * gear * FINAL_DRIVE

        print(f"\nGigi {i} | RPM mesin: {engine_rpm:.0f}")

        if engine_rpm < IDLE_RPM:
            print("Status: Di bawah RPM idle")
            continue

        if engine_rpm > MAX_RPM:
            print("Status: Melebihi RPM maksimum")
            continue

        torque = torque_at(engine_rpm)

        if torque is None:
            print("Status: Kurva torsi tidak tersedia")
            continue

        wheel_torque = torque * gear * FINAL_DRIVE * EFFICIENCY
        engine_force = wheel_torque / WHEEL_RADIUS

        actual_force = min(engine_force, traction_limit)
        reserve = actual_force - required

        print(f"Torsi mesin       : {torque:.0f} Nm")
        print(f"Gaya mesin        : {engine_force:.0f} N")
        print(f"Gaya aktual       : {actual_force:.0f} N")
        print(f"Cadangan gaya     : {reserve:.0f} N")

        if reserve >= 0:
            print("Status: MAMPU mempertahankan kecepatan secara teoritis")
        else:
            print("Status: TIDAK MAMPU mempertahankan kecepatan")

    print("\nCATATAN:")
    print("Distribusi beban poros dan koefisien gesek")
    print("masih berupa asumsi eksperimen.")
    print("Belum menghitung perpindahan beban dinamis,")
    print("slip ban, dan perubahan torsi saat akselerasi.")


if __name__ == "__main__":
    main()
