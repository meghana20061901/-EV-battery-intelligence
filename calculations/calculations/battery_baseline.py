
# EV Battery Intelligence System
# Module 1: Battery Baseline Calculations

# -----------------------------------------
# Battery Pack Parameters
# -----------------------------------------

pack_voltage = 350.0       # Nominal pack voltage (V)
capacity_ah = 60.0        # Battery capacity (Ah)
current = 120.0            # Discharge current (A)
soc_percent = 80.0         # State of Charge (%)

# -----------------------------------------
# Battery Calculations
# -----------------------------------------

# Nominal battery energy
nominal_energy_kwh = (pack_voltage * capacity_ah) / 1000

# Instantaneous battery power
power_kw = (pack_voltage * current) / 1000

# Remaining battery energy based on SOC
remaining_energy_kwh = nominal_energy_kwh * (soc_percent / 100)

# Ideal operating time at constant current
operating_time_hours = capacity_ah / current

# -----------------------------------------
# Display Results
# -----------------------------------------

print("===== EV BATTERY BASELINE ANALYSIS =====")

print(f"Pack Voltage       : {pack_voltage:.2f} V")
print(f"Battery Capacity  : {capacity_ah:.2f} Ah")
print(f"Current           : {current:.2f} A")
print(f"SOC              : {soc_percent:.2f} %")

print("--------------------------------------")

print(f"Nominal Energy    : {nominal_energy_kwh:.2f} kWh")
print(f"Battery Power     : {power_kw:.2f} kW")
print(f"Remaining Energy  : {remaining_energy_kwh:.2f} kWh")
print(f"Operating Time    : {operating_time_hours:.2f} hours")
