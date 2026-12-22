import math

def wheel_rate(spring_rate_n_per_mm, motion_ratio):
    """Wheel rate from spring rate and motion ratio."""
    return spring_rate_n_per_mm * (motion_ratio ** 2)

def natural_frequency_hz(wheel_rate_n_per_mm, sprung_mass_kg):
    """Ride natural frequency for one corner."""
    wheel_rate_n_per_m = wheel_rate_n_per_mm * 1000
    return (1 / (2 * math.pi)) * math.sqrt(wheel_rate_n_per_m / sprung_mass_kg)

def required_spring_rate(target_frequency_hz, sprung_mass_kg, motion_ratio):
    """Spring rate needed to achieve a target ride frequency."""
    required_wheel_rate = ((2 * math.pi * target_frequency_hz) ** 2 * sprung_mass_kg) / 1000
    return required_wheel_rate / (motion_ratio ** 2)

if __name__ == "__main__":
    print("Formula Student Suspension Calculator")
    print("-------------------------------------")

    spring_rate = float(input("Spring rate (N/mm): "))
    motion_ratio = float(input("Motion ratio (spring travel / wheel travel): "))
    sprung_mass = float(input("Sprung mass per corner (kg): "))

    kw = wheel_rate(spring_rate, motion_ratio)
    freq = natural_frequency_hz(kw, sprung_mass)

    print(f"\nWheel rate: {kw:.2f} N/mm")
    print(f"Natural frequency: {freq:.2f} Hz")

    target = float(input("\nTarget frequency (Hz): "))
    needed = required_spring_rate(target, sprung_mass, motion_ratio)
    print(f"Required spring rate: {needed:.2f} N/mm")