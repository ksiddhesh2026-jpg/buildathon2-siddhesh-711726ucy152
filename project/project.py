"""
VoltWise — Location-Aware Home Electricity, Appliance & Solar Optimizer
(Single Module: Streamlit Only, Multi-Color UI)

Run:
    pip install streamlit
    streamlit run project.py
"""

import streamlit as st

st.set_page_config(
    page_title="VoltWise Regional Energy Studio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Multi-color CSS styling for cards, banners, and bars
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #0B1020 0%, #111827 100%);
        color: #F8FAFC;
    }
    .vw-hero {
        background: linear-gradient(120deg, #0EA5E9 0%, #8B5CF6 50%, #EC4899 100%);
        padding: 18px 24px;
        border-radius: 14px;
        margin-bottom: 18px;
        color: #FFFFFF;
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.25);
    }
    .vw-card {
        border-radius: 12px;
        padding: 16px 18px;
        color: #FFFFFF;
        margin-bottom: 12px;
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.28);
    }
    .card-teal   { background: linear-gradient(135deg, #0D9488, #14B8A6); }
    .card-blue   { background: linear-gradient(135deg, #2563EB, #38BDF8); }
    .card-amber  { background: linear-gradient(135deg, #D97706, #F59E0B); }
    .card-pink   { background: linear-gradient(135deg, #DB2777, #F472B6); }
    .card-purple { background: linear-gradient(135deg, #7C3AED, #A78BFA); }
    .vw-card-label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        opacity: 0.9;
    }
    .vw-card-val {
        font-size: 1.75rem;
        font-weight: 800;
        margin-top: 4px;
    }
    .vw-card-sub {
        font-size: 0.82rem;
        opacity: 0.9;
        margin-top: 2px;
    }
    .slab-bar-bg {
        background-color: #1F2937;
        border-radius: 8px;
        height: 14px;
        width: 100%;
        overflow: hidden;
        margin-top: 4px;
        margin-bottom: 10px;
    }
    .region-pill {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
        margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Regional Electricity & Solar Pricing Database
REGIONAL_DATA = {
    "India": {
        "currency": "₹",
        "co2_per_kwh": 0.71,
        "states": {
            "Tamil Nadu (TANGEDCO)": {"rate": 6.50, "fixed": 100, "solar_kw_cost": 52000, "sun_hours": 5.2},
            "Maharashtra (MSEDCL)": {"rate": 8.20, "fixed": 130, "solar_kw_cost": 55000, "sun_hours": 5.0},
            "Karnataka (BESCOM)": {"rate": 7.00, "fixed": 120, "solar_kw_cost": 54000, "sun_hours": 5.1},
            "Delhi (BSES / TPDDL)": {"rate": 6.00, "fixed": 125, "solar_kw_cost": 56000, "sun_hours": 4.9},
            "Gujarat (UGVCL / DGVCL)": {"rate": 5.20, "fixed": 80, "solar_kw_cost": 48000, "sun_hours": 5.5},
            "Kerala (KSEB)": {"rate": 6.80, "fixed": 90, "solar_kw_cost": 55000, "sun_hours": 4.6},
            "Telangana (TSSPDCL)": {"rate": 7.40, "fixed": 100, "solar_kw_cost": 53000, "sun_hours": 5.2},
        },
    },
    "United States": {
        "currency": "$",
        "co2_per_kwh": 0.38,
        "states": {
            "California": {"rate": 0.32, "fixed": 15, "solar_kw_cost": 2900, "sun_hours": 5.5},
            "Texas": {"rate": 0.15, "fixed": 10, "solar_kw_cost": 2600, "sun_hours": 5.2},
            "New York": {"rate": 0.24, "fixed": 18, "solar_kw_cost": 3100, "sun_hours": 4.1},
            "Florida": {"rate": 0.16, "fixed": 12, "solar_kw_cost": 2550, "sun_hours": 5.3},
            "Washington": {"rate": 0.12, "fixed": 10, "solar_kw_cost": 2800, "sun_hours": 3.8},
        },
    },
    "United Kingdom": {
        "currency": "£",
        "co2_per_kwh": 0.21,
        "states": {
            "England": {"rate": 0.24, "fixed": 18, "solar_kw_cost": 1600, "sun_hours": 3.0},
            "Scotland": {"rate": 0.25, "fixed": 19, "solar_kw_cost": 1650, "sun_hours": 2.7},
            "Wales": {"rate": 0.25, "fixed": 18, "solar_kw_cost": 1600, "sun_hours": 2.9},
        },
    },
    "Australia": {
        "currency": "A$",
        "co2_per_kwh": 0.65,
        "states": {
            "New South Wales": {"rate": 0.34, "fixed": 30, "solar_kw_cost": 1150, "sun_hours": 4.8},
            "Victoria": {"rate": 0.30, "fixed": 32, "solar_kw_cost": 1100, "sun_hours": 4.3},
            "Queensland": {"rate": 0.31, "fixed": 28, "solar_kw_cost": 1050, "sun_hours": 5.4},
        },
    },
    "Germany": {
        "currency": "€",
        "co2_per_kwh": 0.35,
        "states": {
            "Bavaria": {"rate": 0.38, "fixed": 14, "solar_kw_cost": 1450, "sun_hours": 3.4},
            "Berlin": {"rate": 0.40, "fixed": 15, "solar_kw_cost": 1500, "sun_hours": 3.1},
            "North Rhine-Westphalia": {"rate": 0.39, "fixed": 14, "solar_kw_cost": 1450, "sun_hours": 3.0},
        },
    },
    "Canada": {
        "currency": "C$",
        "co2_per_kwh": 0.13,
        "states": {
            "Ontario": {"rate": 0.15, "fixed": 28, "solar_kw_cost": 2600, "sun_hours": 3.9},
            "British Columbia": {"rate": 0.12, "fixed": 14, "solar_kw_cost": 2700, "sun_hours": 3.5},
            "Alberta": {"rate": 0.18, "fixed": 25, "solar_kw_cost": 2400, "sun_hours": 4.3},
        },
    },
    "UAE": {
        "currency": "AED ",
        "co2_per_kwh": 0.45,
        "states": {
            "Dubai (DEWA)": {"rate": 0.32, "fixed": 25, "solar_kw_cost": 3800, "sun_hours": 5.9},
            "Abu Dhabi (TAQA)": {"rate": 0.27, "fixed": 20, "solar_kw_cost": 3700, "sun_hours": 5.9},
        },
    },
    "Singapore": {
        "currency": "S$",
        "co2_per_kwh": 0.41,
        "states": {
            "Singapore (SP Group)": {"rate": 0.30, "fixed": 10, "solar_kw_cost": 2200, "sun_hours": 4.4},
        },
    },
}

APPLIANCE_COLORS = [
    "#38BDF8", "#F472B6", "#F59E0B", "#10B981",
    "#A78BFA", "#FB7185", "#2DD4BF", "#FACC15",
]

DEFAULT_APPLIANCES = [
    {"Name": "Split Air Conditioner", "Category": "Cooling", "Watts": 1500, "Hours/Day": 6.0, "Qty": 1, "Enabled": True},
    {"Name": "Refrigerator (Double Door)", "Category": "Kitchen", "Watts": 180, "Hours/Day": 14.0, "Qty": 1, "Enabled": True},
    {"Name": "Water Heater / Geyser", "Category": "Heating", "Watts": 2000, "Hours/Day": 1.0, "Qty": 1, "Enabled": True},
    {"Name": "Ceiling Fans", "Category": "Cooling", "Watts": 70, "Hours/Day": 12.0, "Qty": 3, "Enabled": True},
    {"Name": "LED Lights & Bulbs", "Category": "Lighting", "Watts": 12, "Hours/Day": 6.0, "Qty": 8, "Enabled": True},
    {"Name": "Washing Machine", "Category": "Laundry", "Watts": 500, "Hours/Day": 1.0, "Qty": 1, "Enabled": True},
    {"Name": "Smart TV + Wi-Fi Router", "Category": "Entertainment", "Watts": 110, "Hours/Day": 5.0, "Qty": 1, "Enabled": True},
    {"Name": "Laptop / Desktop Setup", "Category": "Work", "Watts": 140, "Hours/Day": 8.0, "Qty": 1, "Enabled": True},
]


def color_card(title: str, value: str, subtitle: str, css_class: str) -> str:
    return (
        f'<div class="vw-card {css_class}">'
        f'<div class="vw-card-label">{title}</div>'
        f'<div class="vw-card-val">{value}</div>'
        f'<div class="vw-card-sub">{subtitle}</div>'
        f"</div>"
    )


def calculate_slab_bill(units_kwh: float, base_rate: float) -> tuple[float, list[dict]]:
    """Progressive 4-tier electricity slab billing anchored to local base_rate."""
    slabs = [
        ("Tier 1 (0–100 kWh)", 100.0, base_rate * 0.60, "#10B981"),
        ("Tier 2 (101–250 kWh)", 150.0, base_rate * 1.00, "#38BDF8"),
        ("Tier 3 (251–500 kWh)", 250.0, base_rate * 1.35, "#F59E0B"),
        ("Tier 4 (500+ kWh)", float("inf"), base_rate * 1.75, "#EF4444"),
    ]
    remaining = max(0.0, units_kwh)
    total_cost = 0.0
    breakdown = []

    for label, cap, rate, color in slabs:
        used = min(remaining, cap)
        cost = used * rate
        total_cost += cost
        remaining -= used
        breakdown.append({
            "Slab": label,
            "Units (kWh)": round(used, 1),
            "Rate": round(rate, 2),
            "Cost": round(cost, 2),
            "Color": color,
        })
    return total_cost, breakdown


def build_hourly_profile(appliances: list[dict]) -> dict:
    hourly_kw = [0.0] * 24
    for app in appliances:
        if not app["Enabled"]:
            continue
        kw = (app["Watts"] * app["Qty"]) / 1000.0
        cat = app["Category"]

        if cat == "Cooling":
            active_hours = [13, 14, 15, 16, 21, 22, 23, 0, 1, 2]
        elif cat == "Heating":
            active_hours = [6, 7]
        elif cat == "Lighting":
            active_hours = [18, 19, 20, 21, 22, 23]
        elif cat == "Work":
            active_hours = [9, 10, 11, 12, 14, 15, 16, 17]
        elif cat == "Entertainment":
            active_hours = [19, 20, 21, 22, 23]
        elif cat == "Laundry":
            active_hours = [8]
        else:
            active_hours = list(range(24))

        scale = min(1.0, app["Hours/Day"] / max(len(active_hours), 1))
        for h in active_hours:
            hourly_kw[h] += kw * scale

    return {"Load (kW)": [round(v, 2) for v in hourly_kw]}


def rows_to_csv(rows: list[dict]) -> str:
    if not rows:
        return ""
    headers = list(rows[0].keys())
    lines = [",".join(headers)]
    for r in rows:
        lines.append(",".join(str(r[h]) for h in headers))
    return "\n".join(lines)


# Initialize session state
if "appliances" not in st.session_state:
    st.session_state["appliances"] = [dict(a) for a in DEFAULT_APPLIANCES]

# Sidebar: Country & State Selection + Overrides
with st.sidebar:
    st.header("🌍 Location & Tariff")
    country_list = list(REGIONAL_DATA.keys()) + ["Custom Region"]
    country = st.selectbox("Country", country_list, index=0)

    if country != "Custom Region":
        country_info = REGIONAL_DATA[country]
        currency = country_info["currency"]
        co2_factor = country_info["co2_per_kwh"]
        state = st.selectbox("State / Utility Region", list(country_info["states"].keys()))
        region_cfg = country_info["states"][state]
        default_rate = float(region_cfg["rate"])
        default_fixed = int(region_cfg["fixed"])
        default_solar_cost = int(region_cfg["solar_kw_cost"])
        default_sun = float(region_cfg["sun_hours"])
    else:
        custom_country = st.text_input("Country Name", "My Country")
        state = st.text_input("State / City", "My Region")
        currency = st.selectbox("Currency", ["₹", "$", "€", "£", "A$", "C$"])
        co2_factor = 0.50
        default_rate = 7.0
        default_fixed = 100
        default_solar_cost = 50000
        default_sun = 4.5
        country = custom_country

    region_key = f"{country}_{state}"
    st.caption(f"Loaded native rates for **{state}, {country}**")

    base_rate = st.number_input(
        f"Native Unit Rate ({currency}/kWh)",
        min_value=0.05,
        max_value=100.0,
        value=default_rate,
        step=0.05 if default_rate < 2 else 0.5,
        key=f"rate_{region_key}",
    )
    fixed_charge = st.number_input(
        f"Monthly Fixed Charge ({currency})",
        min_value=0,
        max_value=5000,
        value=default_fixed,
        step=5,
        key=f"fixed_{region_key}",
    )
    days_in_month = st.slider("Billing Days", 28, 31, 30)

    st.divider()
    st.header("➕ Add Custom Appliance")
    with st.form("add_appliance_form", clear_on_submit=True):
        new_name = st.text_input("Appliance Name", placeholder="e.g., EV Scooter Charger")
        new_cat = st.selectbox("Category", ["Cooling", "Kitchen", "Heating", "Lighting", "Laundry", "Entertainment", "Work"])
        new_watts = st.number_input("Power (Watts)", min_value=5, max_value=10000, value=600, step=50)
        new_hours = st.slider("Hours / Day", 0.5, 24.0, 2.0, 0.5)
        new_qty = st.number_input("Quantity", min_value=1, max_value=20, value=1)
        if st.form_submit_button("Add to Home", use_container_width=True):
            if new_name.strip():
                st.session_state["appliances"].append({
                    "Name": new_name.strip(),
                    "Category": new_cat,
                    "Watts": int(new_watts),
                    "Hours/Day": float(new_hours),
                    "Qty": int(new_qty),
                    "Enabled": True,
                })
                st.success(f"Added {new_name.strip()}!")

    if st.button("Reset Default Appliances", use_container_width=True):
        st.session_state["appliances"] = [dict(a) for a in DEFAULT_APPLIANCES]
        st.rerun()

# Hero Banner
st.markdown(
    f"""
    <div class="vw-hero">
        <h2 style="margin:0;">⚡ VoltWise — Smart Home Electricity & Solar Optimizer</h2>
        <p style="margin:4px 0 0 0; opacity:0.95;">
            Calculate your bill, spot power-hungry appliances, and estimate solar payback using your local rates.
        </p>
        <div class="region-pill">📍 Active Region: {state}, {country} &nbsp;|&nbsp; Rate: {currency}{base_rate:.2f}/kWh &nbsp;|&nbsp; Grid CO₂: {co2_factor} kg/kWh</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Compute appliance & bill metrics
appliances = st.session_state["appliances"]
app_results = []
total_monthly_kwh = 0.0
peak_watts = 0

for idx, app in enumerate(appliances):
    daily_kwh = (app["Watts"] * app["Hours/Day"] * app["Qty"]) / 1000.0 if app["Enabled"] else 0.0
    monthly_kwh = daily_kwh * days_in_month
    total_monthly_kwh += monthly_kwh
    if app["Enabled"]:
        peak_watts += app["Watts"] * app["Qty"]
    app_results.append({
        "Name": app["Name"],
        "Category": app["Category"],
        "Watts": app["Watts"],
        "Qty": app["Qty"],
        "Hours/Day": app["Hours/Day"],
        "Monthly kWh": round(monthly_kwh, 1),
        "Color": APPLIANCE_COLORS[idx % len(APPLIANCE_COLORS)],
        "Enabled": app["Enabled"],
    })

energy_bill, slab_breakdown = calculate_slab_bill(total_monthly_kwh, base_rate)
total_bill = energy_bill + fixed_charge
co2_kg = total_monthly_kwh * co2_factor

# Multi-Color KPI Row
c1, c2, c3, c4, c5 = st.columns(5)
c1.markdown(color_card("Monthly Consumption", f"{total_monthly_kwh:,.1f} kWh", f"{total_monthly_kwh / days_in_month:.1f} kWh/day", "card-blue"), unsafe_allow_html=True)
c2.markdown(color_card("Estimated Bill", f"{currency}{total_bill:,.2f}", f"Includes {currency}{fixed_charge} fixed", "card-pink"), unsafe_allow_html=True)
c3.markdown(color_card("Effective Rate", f"{currency}{(total_bill / max(total_monthly_kwh, 1)):.2f}", "Per kWh blended", "card-amber"), unsafe_allow_html=True)
c4.markdown(color_card("Connected Load", f"{peak_watts / 1000:.2f} kW", f"{len([a for a in appliances if a['Enabled']])} active devices", "card-purple"), unsafe_allow_html=True)
c5.markdown(color_card("Carbon Footprint", f"{co2_kg:,.0f} kg", f"~{max(1, round(co2_kg / 21))} trees/mo to offset", "card-teal"), unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Appliance Breakdown",
    "📊 Tariff Slabs & 24h Load",
    "☀️ Rooftop Solar Simulator",
    "🛠️ Interactive Device Editor",
])

with tab1:
    col_bars, col_cat = st.columns([1.3, 1.0])
    with col_bars:
        st.subheader("Where Your Electricity Goes")
        active_apps = sorted([a for a in app_results if a["Monthly kWh"] > 0], key=lambda x: x["Monthly kWh"], reverse=True)
        if not active_apps:
            st.warning("No active appliances. Enable at least one device in the Interactive Device Editor.")
        else:
            for item in active_apps:
                share = (item["Monthly kWh"] / total_monthly_kwh) * 100.0
                est_cost = (item["Monthly kWh"] / total_monthly_kwh) * energy_bill
                st.markdown(
                    f"**{item['Name']}** ({item['Category']}) — "
                    f"**{item['Monthly kWh']} kWh** ({share:.1f}% • ~{currency}{est_cost:,.2f})"
                    f'<div class="slab-bar-bg">'
                    f'<div style="width:{min(share, 100):.1f}%; background:{item["Color"]}; height:14px; border-radius:8px;"></div>'
                    f"</div>",
                    unsafe_allow_html=True,
                )

    with col_cat:
        st.subheader("Consumption by Category (kWh)")
        cat_totals = {}
        for item in app_results:
            cat_totals[item["Category"]] = round(cat_totals.get(item["Category"], 0.0) + item["Monthly kWh"], 1)
        st.bar_chart(cat_totals, color="#38BDF8")

with tab2:
    c_slab, c_load = st.columns([1.0, 1.2])
    with c_slab:
        st.subheader(f"Tariff Slab Breakdown ({state})")
        for s in slab_breakdown:
            pct = (s["Units (kWh)"] / max(total_monthly_kwh, 1.0)) * 100.0
            st.markdown(
                f"**{s['Slab']}** — {s['Units (kWh)']} kWh @ {currency}{s['Rate']:.2f}/kWh = **{currency}{s['Cost']:,.2f}**"
                f'<div class="slab-bar-bg">'
                f'<div style="width:{min(pct, 100):.1f}%; background:{s["Color"]}; height:14px; border-radius:8px;"></div>'
                f"</div>",
                unsafe_allow_html=True,
            )

    with c_load:
        st.subheader("Estimated 24-Hour Household Load Profile (kW)")
        st.area_chart(build_hourly_profile(appliances), color="#A78BFA")
        st.caption("Peak evening hours (18:00–23:00) combine cooling, lighting, and entertainment.")

with tab3:
    st.subheader(f"☀️ Rooftop Solar ROI for {state}, {country}")
    s1, s2, s3 = st.columns(3)
    solar_kw = s1.slider("Solar System Size (kW)", 1.0, 10.0, 3.0, 0.5)
    cost_per_kw = s2.number_input(
        f"Local Install Cost per kW ({currency})",
        min_value=500,
        max_value=200_000,
        value=default_solar_cost,
        step=100 if default_solar_cost < 5000 else 2500,
        key=f"solar_cost_{region_key}",
    )
    sun_hours = s3.slider(
        "Peak Sun Hours / Day",
        min_value=2.0,
        max_value=7.0,
        value=default_sun,
        step=0.1,
        key=f"sun_{region_key}",
    )

    monthly_solar_kwh = solar_kw * sun_hours * days_in_month * 0.82
    net_grid_kwh = max(0.0, total_monthly_kwh - monthly_solar_kwh)
    new_energy_bill, _ = calculate_slab_bill(net_grid_kwh, base_rate)
    new_total_bill = new_energy_bill + fixed_charge
    monthly_savings = max(0.0, total_bill - new_total_bill)
    install_cost = solar_kw * cost_per_kw
    payback_years = (install_cost / (monthly_savings * 12)) if monthly_savings > 0 else 99.0

    r1, r2, r3, r4 = st.columns(4)
    r1.markdown(color_card("Solar Generation", f"{monthly_solar_kwh:,.0f} kWh", "Per month", "card-amber"), unsafe_allow_html=True)
    r2.markdown(color_card("New Monthly Bill", f"{currency}{new_total_bill:,.2f}", f"Down from {currency}{total_bill:,.2f}", "card-teal"), unsafe_allow_html=True)
    r3.markdown(color_card("Monthly Savings", f"{currency}{monthly_savings:,.2f}", f"{currency}{monthly_savings * 12:,.0f}/year", "card-blue"), unsafe_allow_html=True)
    r4.markdown(color_card("Payback Period", f"{payback_years:.1f} yrs", f"Install cost: {currency}{install_cost:,.0f}", "card-purple"), unsafe_allow_html=True)

    cum_solar = [round((monthly_savings * 12 * yr) - install_cost) for yr in range(1, 11)]
    st.line_chart({"Net Cumulative Solar Profit": cum_solar}, color="#10B981")

with tab4:
    st.subheader("Toggle or Adjust Your Home Appliances")
    for idx, app in enumerate(appliances):
        e1, e2, e3, e4, e5 = st.columns([1.8, 0.8, 1.0, 1.0, 0.6])
        app["Enabled"] = e1.checkbox(f"{app['Name']} ({app['Category']})", value=app["Enabled"], key=f"en_{idx}")
        e2.write(f"**{app['Watts']} W**")
        app["Hours/Day"] = e3.number_input("Hrs/Day", 0.0, 24.0, float(app["Hours/Day"]), 0.5, key=f"hr_{idx}")
        app["Qty"] = e4.number_input("Qty", 1, 20, int(app["Qty"]), 1, key=f"qt_{idx}")
        if e5.button("🗑️", key=f"del_{idx}"):
            st.session_state["appliances"].pop(idx)
            st.rerun()

    csv_out = rows_to_csv([
        {
            "Country": country,
            "State": state,
            "Name": a["Name"],
            "Category": a["Category"],
            "Watts": a["Watts"],
            "Qty": a["Qty"],
            "Hours/Day": a["Hours/Day"],
            "Monthly kWh": a["Monthly kWh"],
        }
        for a in app_results
    ])
    st.download_button(
        "Download Regional Home Energy Audit (CSV)",
        data=csv_out.encode("utf-8"),
        file_name="voltwise_regional_audit.csv",
        mime="text/csv",
    )
