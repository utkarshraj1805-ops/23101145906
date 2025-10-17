# --- LIBRARY IMPORT ---
import math
import time
# --- ANSI COLOR CODES 23101145906 ---
R = '\033[0m'    # Reset
B = '\033[1m'    # Bold
CYAN = '\033[96m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
L_GRAY = '\033[37m'
W_BG = '\033[107m' # White background
B_BG = '\033[44m'  # Blue background
Y_BG = '\033[43m'  # Yellow background

# --- CONSTANTS ---
G_ACCELERATION = 9.81           # Acceleration due to Gravity (m/s^2)
RHO_WATER_REF = 1000.0          # Reference Density for Specific Gravity (kg/m^3)
MU_0_WATER = 1.79e-3            # Dynamic Viscosity of Water at 0 deg C (Pa·s)
MU_EXP_COEFF = 0.025            # Empirical exponential coefficient for viscosity

# --- WELCOME SCREEN ---
print(B_BG + L_GRAY + "=" * 60 + R)
print(B_BG + L_GRAY + f"|{' ' * 13}STOKES' LAW SETTLING VELOCITY CALCULATOR {' ' * 13}|" + R)
print(B_BG + L_GRAY + "=" * 60 + R)
print(f"{CYAN}Gravity (g) is fixed at {B}{G_ACCELERATION}{CYAN} m/s^2.{R}")
print(CYAN + "=" * 60 + R)
time.sleep(0.5)

# Initialize variables
rho_p = 0.0                     # Particle density (kg/m^3)
rho_f = 0.0                     # Fluid density (kg/m^3)
T = 0.0                         # Temperature (deg C)
choice_rho_p = "0"              # Density choice holder
mu = 0.0                        # Dynamic Fluid Viscosity (Pa*s)

print(Y_BG + B + "\n--- STEP 1: PARTICLE DENSITY & FLUID PROPERTIES ---" + R)
print(B + "How would you like to provide the Particle Density?" + R)
print("1. Enter Particle Density (rho_p) and Fluid Density (rho_f) directly. (Units: kg/m^3)")
print("2. Enter Specific Gravity (SG_p), assuming fixed Fluid Density (rho_f) = 1000 kg/m^3.")
print("3. Enter Specific Gravity (SG_p) and Water Temperature (T in deg C) to find actual Fluid Density (rho_f) AND Dynamic Viscosity (mu).")
#reg.no.23101145906
choice_rho_p = input(B + CYAN + "Enter choice (1, 2, or 3): " + R)

if choice_rho_p == "1":
    rho_p = float(input(f"1a. Enter Particle Density ({B}rho_p{R}) in {MAGENTA}kg/m^3{R}: "))
    
elif choice_rho_p == "2":
    sg_p = float(input("2a. Enter Particle Specific Gravity (SG_p) (unitless): "))
    rho_f = RHO_WATER_REF  # fixed fluid density
    rho_p = sg_p * rho_f   # Calculating particle density
    print(f"-> Fluid Density ({B}rho_f{R}) : {GREEN}{rho_f}{R} kg/m^3")
    print(f"-> Calculated Particle Density ({B}rho_p{R}): {GREEN}{rho_p}{R} kg/m^3")

elif choice_rho_p == "3":
    sg_p = float(input("3a. Enter Particle Specific Gravity (SG_p) (unitless): "))
    T = float(input("3b. Enter Water Temperature (T) in degrees C (0 to 100 C): "))
    # rho_f(T) = 1000 * [1 - ((T-4)^2) / 50000]
    T_minus_4 = T - 4.0
    rho_f_at_T = 1000.0 * (1.0 - (T_minus_4 ** 2) / 50000.0) 
    # Calculating Dynamic Viscosity (mu):
    # mu(T) = mu_0 * exp(-k * T) where mu_0 = 1.79e-3 Pa*s and k = 0.025
    mu = MU_0_WATER * math.exp(-MU_EXP_COEFF * T)
    rho_f = rho_f_at_T
    rho_p = sg_p * rho_f
    
    print(f"-> Water Temp ({B}T{R}) set to: {YELLOW}{T}{R} deg C")
    print(f"-> Fluid Density ({B}rho_f{R}) calculated at T: {GREEN}{rho_f:.4f}{R} kg/m^3")
    print(f"-> Calculated Dynamic Viscosity ({B}mu{R}) at T: {GREEN}{mu:.6e}{R} Pa·s")
    print(f"-> Calculated Particle Density ({B}rho_p{R}): {GREEN}{rho_p:.4f}{R} kg/m^3")

else:
    print(RED + B + "\n!!! Invalid choice for Particle Density input. !!!" + R)
    time.sleep(20)
    exit()

print(CYAN + "\n" + "-" * 60 + R)
print(B + BLUE + "--- STEP 2: REMAINING INPUTS (Diameter & Viscosity) ---" + R)
print("Please provide the following data with the specified units.")

if choice_rho_p == "1":
    rho_f = float(input(f"1b. Enter Fluid Density ({B}rho_f{R}) in {MAGENTA}kg/m^3{R}: "))

d_p = float(input(f"1. Enter Particle Diameter ({B}d_p{R}) in {MAGENTA}m{R}: "))

if choice_rho_p != "3":
    # If option 3 was chosen, mu is already calculated based on temperature.
    # Otherwise, we need to ask for it manually.
    #reg. no. 23101145906
    mu = float(input(f"2. Enter Dynamic Fluid Viscosity ({B}mu{R}) in {MAGENTA}Pa·s{R}: "))
    if choice_rho_p == "1" or choice_rho_p == "2":
        print(f"-> You provided Dynamic Fluid Viscosity ({B}mu{R}): {GREEN}{mu:.6e}{R} Pa·s")

# Check for zero or negative diameter
if d_p <= 0: 
    print(RED + B + "\n!!! ERROR: Particle Diameter (d_p) must be greater than zero. !!!" + R)
    time.sleep(20)
    exit()

# Check for fluid properties
if mu <= 0 or rho_f <= 0:
    print(RED + B + "\n!!! ERROR: Viscosity (mu) and Fluid Density (rho_f) must be positive values. !!!" + R)
    time.sleep(20)
    exit()

# Check for zero difference (particle density must be greater than fluid density for settling)
density_diff = rho_p - rho_f
if density_diff <= 0:
    print(YELLOW + B + "\n!!! WARNING: Particle density is less than or equal to fluid density. !!!" + R)
    print(YELLOW + "The particle will float or remain suspended. Settling Velocity (Vs) is 0 m/s." + R)
    time.sleep(20)
    exit()
    
# --- CALCULATION ---
# Stokes' Law: Vs = [ g * (rho_p - rho_f) * d_p^2 ] / (18 * mu)
numerator = G_ACCELERATION * density_diff * (d_p ** 2)
denominator = 18.0 * mu
settling_velocity = numerator / denominator
reynolds_number = (settling_velocity * rho_f * d_p) / mu
#reg. no. 23101145906
# --- FLOW REGIME DETERMINATION ---
condition= "Laminar Flow (Re < 1)"
accuracy_note = "Stokes' Law is VALID and accurate for this condition."
output_color = GREEN

if reynolds_number >= 1.0 and reynolds_number <= 1000.0:
    condition= "Transition Flow (1 <= Re <= 1000)"
    accuracy_note = "Stokes' Law is INACCURATE here. The actual velocity is lower."
    output_color = YELLOW
elif reynolds_number > 1000.0:
    condition= "Turbulent Flow (Re > 1000)"
    accuracy_note = "CRITICAL WARNING: Stokes' Law is INACCURATE for this condition."
    output_color = RED
#reg. no. 23101145906
# --- OUTPUT ---
print(B_BG + L_GRAY + "\n" + "=" * 60 + R)
print(B_BG + L_GRAY + B + f"|{' ' * 10} FINAL SETTLING CALCULATION RESULTS {' ' * 10}|" + R)
print(B_BG + L_GRAY + "=" * 60 + R)

print(f"{BLUE}>> Settling Velocity ({B}Vs{R}{BLUE}):{R} {MAGENTA}{B}{settling_velocity:.6f}{R} m/s")

print(L_GRAY + "-" * 60 + R)
print(f"{BLUE}Calculated Reynolds Number ({B}Re{R}{BLUE}):{R} {CYAN}{reynolds_number:.4f}{R}")
print(f"{BLUE}Determined Flow Regime:{R} {output_color}{B}{condition}{R}")
print(f"{output_color}{B}Accuracy Note:{R} {output_color}{accuracy_note}{R}")
print(B_BG + L_GRAY + "=" * 60 + R)

time.sleep(20)
