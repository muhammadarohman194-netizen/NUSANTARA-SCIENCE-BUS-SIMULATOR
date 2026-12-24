import math

# ==========================================
# NUSANTARA SCIENCE BUS SIMULATOR
# POWERTRAIN & TRACTION SIMULATOR V3
# Konfigurasi: 6x2, gandar ketiga penggerak
# ==========================================

G = 9.80665

# Data bus prototype
DEFAULT_MASS = 15000
WHEEL_RADIUS = 0.50
WHEELBASE = 6.0
CG_HEIGHT = 1.20

# Powertrain
FINAL_DRIVE = 4.5
EFFICIENCY = 0.90
IDLE_RPM = 600
MAX_RPM = 2200

GEARS = [8.0, 5.0, 3.2, 2.2, 1.6, 1.2]

TORQUE_CURVE = [
    (600, 500),
    (800, 800),
    (1000, 1000),
    (1200, 1150),
    (1400, 1200),
    (1600, 1150),
    (1800, 1050),
    (2000, 900),
    (2200, 700),
]

# Hambatan kendaraan
ROLLING_COEFFICIENT = 0.012
AIR_DENSITY = 1.225
DRAG_COEFFICIENT = 0.60
FRONTAL_AREA = 8.0

# Asumsi konfigurasi 6x2:
# Gandar ketiga adalah gandar penggerak.
STATIC_DRIVE_LOAD_FRACTION = 0.40
TIRE_FRICTION = 0.35


def interpolate_torque(rpm):
    for i in range(len(TORQUE_CURVE) - 1):
        rpm1, torque1 = TORQUE_CURVE[i]
        rpm2, torque2 = TORQUE_CURVE[i + 1]

        if rpm1 <= rpm <= rpm2:
            ratio = (rpm - rpm1) / (rpm2 - rpm1)
            return torque1 + ratio * (torque2 - torque1)

    return None


def calculate_resistance(mass, slope, speed):
    angle = math.atan(slope / 100)
    normal_force = mass * G * math.cos(angle)

    grade_force = mass * G * math.sin(angle)

    rolling_force = (
        ROLLING_COEFFICIENT * normal_force
    )

    speed_ms = speed / 3.6

    aero_force = (
        0.5
        * AIR_DENSITY
        * DRAG_COEFFICIENT
        * FRONTAL_AREA
        * speed_ms ** 2
    )

    total = grade_force + rolling_force + aero_force

    return (
        angle,
        normal_force,
        grade_force,
        rolling_force,
        aero_force,
        total,
    )


def calculate_gear(
    gear_number,
    gear_ratio,
    mass,
    speed,
    throttle,
    slope,
    normal_force,
    required_force,
):
    wheel_rpm = (
        speed / 3.6
        / (2 * math.pi * WHEEL_RADIUS)
        * 60
    )

    engine_rpm = (
        wheel_rpm * gear_ratio * FINAL_DRIVE
    )

    if engine_rpm > MAX_RPM:
        return {"status": "over_rpm", "rpm": engine_rpm}

    if engine_rpm < IDLE_RPM:
        return {"status": "under_idle", "rpm": engine_rpm}

    base_torque = interpolate_torque(engine_rpm)

    if base_torque is None:
        return {"status": "no_torque", "rpm": engine_rpm}

    # Model sederhana: torsi mengikuti persentase pedal gas.
    engine_torque = base_torque * throttle / 100

    wheel_torque = (
        engine_torque
        * gear_ratio
        * FINAL_DRIVE
        * EFFICIENCY
    )

    engine_force = wheel_torque / WHEEL_RADIUS

    # Perkiraan perpindahan beban ke belakang saat menanjak.
    grade_transfer = (
        mass
        * G
        * math.sin(math.atan(slope / 100))
        * CG_HEIGHT
        / WHEELBASE
    )

    # Beban dasar gandar ketiga.
    base_drive_load = (
        normal_force * STATIC_DRIVE_LOAD_FRACTION
    )

    acceleration = 0.0
    actual_force = 0.0
    drive_normal = base_drive_load

    # Iterasi sederhana untuk memperhitungkan
    # perpindahan beban akibat akselerasi.
    for _ in range(20):
        acceleration_transfer = (
            mass * acceleration * CG_HEIGHT / WHEELBASE
        )

        drive_normal = (
            base_drive_load
            + grade_transfer
            + acceleration_transfer
        )

        drive_normal = max(
            0.0,
            min(normal_force, drive_normal)
        )

        traction_limit = TIRE_FRICTION * drive_normal

        actual_force = min(
            engine_force,
            traction_limit
        )

        new_acceleration = (
            actual_force - required_force
        ) / mass

        if abs(new_acceleration - acceleration) < 0.0001:
            acceleration = new_acceleration
            break

        acceleration = new_acceleration

    # Hitung ulang hasil akhir.
    acceleration_transfer = (
        mass * acceleration * CG_HEIGHT / WHEELBASE
    )

    drive_normal = max(
        0.0,
        min(
            normal_force,
            base_drive_load
            + grade_transfer
            + acceleration_transfer
        )
    )

    traction_limit = TIRE_FRICTION * drive_normal

    actual_force = min(engine_force, traction_limit)

    acceleration = (
        actual_force - required_force
    ) / mass

    traction_utilization = (
        engine_force / traction_limit
        if traction_limit > 0 else 0
    )

    slip_risk = engine_force > traction_limit

    reserve = actual_force - required_force

    if slip_risk:
        status = "RISIKO SLIP BAN"
    elif reserve >= 0:
        status = "MAMPU secara teoritis"
    else:
        status = "TIDAK MAMPU mempertahankan kecepatan"

    return {
        "status": status,
        "rpm": engine_rpm,
        "torque": engine_torque,
        "engine_force": engine_force,
        "actual_force": actual_force,
        "drive_normal": drive_normal,
        "traction_limit": traction_limit,
        "utilization": traction_utilization,
        "slip": slip_risk,
        "reserve": reserve,
        "acceleration": acceleration,
    }


def main():
    print("\n=== NSBS POWERTRAIN & TRACTION V3 ===")
    print("Konfigurasi: 6x2, gandar ketiga penggerak\n")

    mass_text = input(
        "Massa bus (kg) [15000]: "
    ).strip()

    slope = float(input("Kemiringan jalan (%): "))
    speed = float(input("Kecepatan bus (km/jam): "))
    throttle = float(input("Pedal gas (%) [100]: ") or "100")

    mass = float(mass_text) if mass_text else DEFAULT_MASS

    if mass <= 0 or speed < 0 or not 0 <= throttle <= 100:
        print("Input tidak valid.")
        return

    (
        angle,
        normal_force,
        grade_force,
        rolling_force,
        aero_force,
        required_force,
    ) = calculate_resistance(mass, slope, speed)

    print("\n=== KEBUTUHAN GAYA ===")
    print(f"Massa bus          : {mass:.0f} kg")
    print(f"Sudut tanjakan     : {math.degrees(angle):.2f} derajat")
    print(f"Gaya tanjakan      : {grade_force:.0f} N")
    print(f"Hambatan gulir     : {rolling_force:.0f} N")
    print(f"Hambatan udara     : {aero_force:.0f} N")
    print(f"Total kebutuhan    : {required_force:.0f} N")

    print("\n=== ANALISIS GANDAR KETIGA ===")
    print(
        "Beban dasar gandar penggerak: "
        f"{normal_force * STATIC_DRIVE_LOAD_FRACTION:.0f} N"
    )
    print(f"Koefisien gesek asumsi       : {TIRE_FRICTION:.2f}")

    results = []

    print("\n=== ANALISIS TRANSMISI ===")

    for index, ratio in enumerate(GEARS, start=1):
        result = calculate_gear(
            index,
            ratio,
            mass,
            speed,
            throttle,
            slope,
            normal_force,
            required_force,
        )

        results.append((index, result))

        print(f"\nGIGI {index} | Rasio: {ratio}")

        if result["status"] == "over_rpm":
            print(f"RPM mesin: {result['rpm']:.0f}")
            print("Status: Melebihi RPM maksimum")
            continue

        if result["status"] == "under_idle":
            print(f"RPM mesin: {result['rpm']:.0f}")
            print("Status: Di bawah RPM idle")
            continue

        if result["status"] == "no_torque":
            print("Data torsi tidak tersedia.")
            continue

        print(f"RPM mesin          : {result['rpm']:.0f}")
        print(f"Torsi mesin        : {result['torque']:.0f} Nm")
        print(f"Gaya mesin         : {result['engine_force']:.0f} N")
        print(f"Beban gandar 3     : {result['drive_normal']:.0f} N")
        print(f"Batas traksi       : {result['traction_limit']:.0f} N")
        print(f"Gaya aktual        : {result['actual_force']:.0f} N")
        print(f"Pemakaian traksi   : {result['utilization'] * 100:.1f}%")
        print(f"Cadangan gaya      : {result['reserve']:.0f} N")
        print(f"Percepatan         : {result['acceleration']:.3f} m/s2")
        print(f"Status             : {result['status']}")

    print("\n=== CATATAN MODEL V3 ===")
    print("- Slip ban ditandai saat gaya mesin melewati batas traksi.")
    print("- Beban gandar berubah akibat tanjakan dan akselerasi.")
    print("- Torsi berubah mengikuti RPM dan input pedal gas.")
    print("- Model belum menghitung slip ratio ban secara detail.")
    print("- Belum ada simulasi kopling, perpindahan gigi, ABS, atau retarder.")
    print("- Distribusi beban, tinggi pusat massa, dan gesekan masih asumsi.")


if __name__ == "__main__":
    main()
