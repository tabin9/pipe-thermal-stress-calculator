# ---------------------------------------------
# PIPE THERMAL STRESS & EXPANSION CALCULATOR
# Inspired by AutoPIPE (Simplified)
# ---------------------------------------------

# Material properties (hardcoded)
materials = {
    "carbon_steel": {
        "E": 200e9,      # Young's Modulus in Pascals
        "alpha": 12e-6   # Coefficient of thermal expansion (1/°C)
    },
    "stainless_steel": {
        "E": 193e9,
        "alpha": 17e-6
    }
}

# ---------------------------------------------
# Program Start
# ---------------------------------------------

print("PIPE THERMAL STRESS & EXPANSION CALCULATOR")
print("------------------------------------------")

# Take user inputs
length_m = float(input("Enter pipe length (in meters): "))
delta_T = float(input("Enter temperature change (°C): "))

print("\nSelect pipe material:")
print("1. Carbon Steel")
print("2. Stainless Steel")

choice = input("Enter choice (1 or 2): ")

# Material selection
if choice == "1":
    material = materials["carbon_steel"]
    material_name = "Carbon Steel"
elif choice == "2":
    material = materials["stainless_steel"]
    material_name = "Stainless Steel"
else:
    print("Invalid material selection. Exiting program.")
    exit()

# ---------------------------------------------
# Calculations
# ---------------------------------------------

# Convert length from meters to millimeters
length_mm = length_m * 1000

# Get material properties
E = material["E"]
alpha = material["alpha"]

# Thermal expansion calculation
delta_L = alpha * length_mm * delta_T  # mm

# Axial thermal stress (fully restrained case)
stress_pa = E * alpha * delta_T
stress_mpa = stress_pa / 1e6  # Convert to MPa

# ---------------------------------------------
# Results
# ---------------------------------------------

print("\nRESULTS")
print("-------")
print(f"Material: {material_name}")
print(f"Pipe Length: {length_m} m")
print(f"Temperature Change: {delta_T} °C")

print(f"\nFree Thermal Expansion: {delta_L:.2f} mm")
print(f"Axial Thermal Stress (Fully Restrained): {stress_mpa:.2f} MPa")

# ---------------------------------------------
# Engineering Interpretation
# ---------------------------------------------

print("\nENGINEERING INTERPRETATION")
print("--------------------------")
print("• If the pipe is free to expand, it will elongate by the amount shown above.")
print("• If the pipe is fully restrained by anchors, thermal stress develops.")
print("• AutoPIPE evaluates these stresses considering supports, bends, and flexibility.")
print("• This program demonstrates the core thermal stress principle used in pipe stress analysis.")
print("\nAssumptions:")
print("• Linear elastic behavior")
print("• Uniform temperature change")
print("• No pressure or bending loads considered")