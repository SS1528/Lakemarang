# Water Quality Analysis Program with Interactive Simulation
# This program analyzes water quality parameters for a lake ecosystem using Streamlit

import streamlit as st
import matplotlib.pyplot as plt

# Healthy ranges for freshwater lakes - 3 level classification
# pH ranges
ph_danger_low = (0, 5.4)
ph_warning_low = (5.5, 6.4)
ph_healthy = (6.5, 8.5)
ph_warning_high = (8.6, 9.0)
ph_danger_high = (9.1, 14)

# TDS ranges
tds_danger_low = (0, 49)
tds_warning_low = (50, 99)
tds_healthy = (100, 500)
tds_warning_high = (501, 1000)
tds_danger_high = (1001, 2000)

# DO ranges
do_danger_low = (0, 2.9)
do_warning_low = (3, 4.9)
do_healthy = (5, 10)
do_warning_high = (10.1, 12)
do_danger_high = (12.1, 20)

# Function to check if a parameter is within healthy range
def check_parameter(value, danger_low, warning_low, healthy, warning_high, danger_high):
    if healthy[0] <= value <= healthy[1]:
        return "Healthy", "green"
    elif (warning_low[0] <= value <= warning_low[1]) or (warning_high[0] <= value <= warning_high[1]):
        return "Environmental Stress", "yellow"
    elif (danger_low[0] <= value <= danger_low[1]) or (danger_high[0] <= value <= danger_high[1]):
        return "Ecological Danger", "red"
    else:
        return "Out of Range", "gray"

# Streamlit app
st.title("Lake Water Quality Analysis Simulation")

st.markdown("Adjust the sliders to simulate different pollution levels and see how it affects the lake's health.")

# Create two columns for side-by-side layout
col_sliders, col_graph = st.columns([1, 1.2], gap="medium")

# LEFT COLUMN: Sliders
with col_sliders:
    st.subheader("Control Parameters")
    ph_value = st.slider("pH Level", min_value=0.0, max_value=14.0, value=7.4, step=0.1)
    tds_value = st.slider("Total Dissolved Solids (TDS) in mg/L", min_value=0, max_value=1000, value=200, step=10)
    do_value = st.slider("Dissolved Oxygen (DO) in mg/L", min_value=0.0, max_value=20.0, value=8.0, step=0.1)
    
    st.divider()
    
    # Check each parameter
    ph_status, ph_color = check_parameter(ph_value, ph_danger_low, ph_warning_low, ph_healthy, ph_warning_high, ph_danger_high)
    tds_status, tds_color = check_parameter(tds_value, tds_danger_low, tds_warning_low, tds_healthy, tds_warning_high, tds_danger_high)
    do_status, do_color = check_parameter(do_value, do_danger_low, do_warning_low, do_healthy, do_warning_high, do_danger_high)
    
    # Display statuses with color coding
    st.subheader("Parameter Status:")
    if ph_status == "Healthy":
        st.write(f"🟢 pH: **{ph_status}**")
    elif ph_status == "Environmental Stress":
        st.write(f"🟡 pH: **{ph_status}**")
    else:
        st.write(f"🔴 pH: **{ph_status}**")
    
    if tds_status == "Healthy":
        st.write(f"🟢 TDS: **{tds_status}**")
    elif tds_status == "Environmental Stress":
        st.write(f"🟡 TDS: **{tds_status}**")
    else:
        st.write(f"🔴 TDS: **{tds_status}**")
    
    if do_status == "Healthy":
        st.write(f"🟢 Dissolved Oxygen: **{do_status}**")
    elif do_status == "Environmental Stress":
        st.write(f"🟡 Dissolved Oxygen: **{do_status}**")
    else:
        st.write(f"🔴 Dissolved Oxygen: **{do_status}**")
    
    # Determine overall lake health
    all_healthy = all([
        ph_status == "Healthy",
        tds_status == "Healthy",
        do_status == "Healthy"
    ])
    
    st.divider()
    st.subheader("Overall Assessment:")
    if all_healthy:
        st.success("Lake ecosystem is healthy!")
    elif all([ph_status != "Ecological Danger", tds_status != "Ecological Danger", do_status != "Ecological Danger"]):
        st.warning("Lake ecosystem experiencing environmental stress.")
    else:
        st.error("Lake ecosystem in ecological danger!")

# RIGHT COLUMN: Graph
with col_graph:
    st.subheader("Water Quality Visualization")
    
    parameters = ['pH', 'TDS (mg/L)', 'DO (mg/L)']
    values = [ph_value, tds_value, do_value]
    
    fig, ax = plt.subplots(figsize=(8, 6))
    # Color bars based on health status with enhanced brightness
    enhanced_colors = []
    for color in [ph_color, tds_color, do_color]:
        if color == 'green':
            enhanced_colors.append('#00AA00')  # Brighter green
        elif color == 'yellow':
            enhanced_colors.append('#FFD700')  # Darker gold
        else:  # red
            enhanced_colors.append('#FF3333')  # Brighter red
    
    bars = ax.bar(parameters, values, color=enhanced_colors, alpha=1.0, edgecolor='black', linewidth=2.5)
    ax.set_title('Lake Water Quality Parameters', fontsize=14, fontweight='bold')
    ax.set_ylabel('Measured Values', fontsize=12)
    ax.set_ylim(0, max(values) + 50)
    # Use symlog scale to expand 0-20 range while balancing with higher values
    ax.set_yscale('symlog', linthresh=25)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Set simple number tick labels
    from matplotlib.ticker import StrMethodFormatter
    ax.yaxis.set_major_formatter(StrMethodFormatter('{x:.0f}'))
    
    # Add value labels inside bars for visibility
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width()/2, v / 2, f'{v:.1f}', ha='center', va='center', fontweight='bold', color='black', fontsize=11)
    
    st.pyplot(fig, width='stretch')
