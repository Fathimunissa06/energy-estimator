import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Energy Estimator", layout="centered")
st.title("🏠 Household Energy Consumption Estimator")

st.markdown("Enter how many of each appliance you use to estimate your monthly energy usage:")

# Appliance Inputs
fans = st.number_input("Number of Fans", min_value=0, step=1)
lights = st.number_input("Number of Lights", min_value=0, step=1)
acs = st.number_input("Number of Air Conditioners", min_value=0, step=1)
fridges = st.number_input("Number of Fridges", min_value=0, step=1)
washing_machines = st.number_input("Number of Washing Machines", min_value=0, step=1)
ev_chargers = st.number_input("Number of EV Chargers", min_value=0, step=1)

# Assumed power rating (Watts) and usage (hours per day)
appliance_data = {
    "Fan": (fans, 75, 10),
    "Light": (lights, 20, 6),
    "AC": (acs, 1500, 6),
    "Fridge": (fridges, 150, 24),
    "Washing Machine": (washing_machines, 500, 1),
    "EV Charger": (ev_chargers, 2000, 2),
}

# Function to calculate kWh
def calc_kwh(count, watt, hours_per_day):
    return count * watt * hours_per_day * 30 / 1000

energy_breakdown = {}
total_energy = 0

# Calculate energy for each appliance
for appliance, (count, watt, hours) in appliance_data.items():
    energy = calc_kwh(count, watt, hours)
    energy_breakdown[appliance] = energy
    total_energy += energy

# Display total
st.subheader("🔋 Estimated Monthly Energy Consumption")
st.success(f"**{total_energy:.2f} kWh**")

# Matplotlib Pie Chart
st.subheader("📊 Appliance-wise Energy Breakdown")

# Filter out zero entries
filtered = {k: v for k, v in energy_breakdown.items() if v > 0}
if filtered:
    fig, ax = plt.subplots()
    ax.pie(filtered.values(), labels=filtered.keys(), autopct='%1.1f%%', startangle=90)
    ax.axis('equal')
    st.pyplot(fig)
else:
    st.info("No appliances selected yet.")

# Recommendations
st.markdown("### 💡 Energy Saving Tips")
if acs > 0:
    st.info("Use ACs at 24°C and keep doors closed to save power.")
if ev_chargers > 0:
    st.info("Consider installing a separate EV meter to optimize charging costs.")
if lights > 5:
    st.info("Switch to LED lights to reduce lighting energy by 80%.")
if total_energy > 300:
    st.warning("Your energy usage is high. Explore solar panels or energy audits.")

