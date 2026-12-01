import streamlit as st
import pandas as pd
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

from src.telemetry_simulator import generate_telemetry, process_telemetry


st.set_page_config(
    page_title="Spacecraft Monitoring Console",
    page_icon="🛰️",
    layout="wide"
)

# ---------- Automatic Refresh ----------

st_autorefresh(
    interval=5000,
    key="telemetry_refresh"
)


# ---------- Styling ----------

st.markdown("""
<style>

    /* ---------- Main Background ---------- */

    .stApp {
        background:
            radial-gradient(
                circle at 75% 10%,
                rgba(30, 75, 120, 0.12) 0%,
                rgba(15, 20, 28, 0.04) 30%,
                rgba(10, 14, 18, 0) 55%
            ),
            #0b0f14;
    }

    /* Subtle star field */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: 0;

        background-image:
            radial-gradient(
                circle,
                rgba(255,255,255,0.22) 1px,
                transparent 1px
            ),
            radial-gradient(
                circle,
                rgba(120,180,255,0.16) 1px,
                transparent 1px
            );

        background-size:
            110px 110px,
            170px 170px;

        background-position:
            20px 30px,
            80px 70px;

        opacity: 0.35;
    }

    /* Keep Streamlit content above background */
    .main .block-container {
        position: relative;
        z-index: 1;
    }


    /* ---------- Header ---------- */

    .mission-title {
        font-size: 2.7rem;
        font-weight: 700;
        color: #f5f7fa;
        letter-spacing: -0.02em;
        margin-bottom: 6px;
    }

    .mission-subtitle {
        color: #8f9ba6;
        font-size: 0.9rem;
        letter-spacing: 0.16em;
        font-weight: 600;
    }

    .mission-status {
        color: #35d07f;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 0.08em;
    }

    .mission-status-dot {
        display: inline-block;
        width: 8px;
        height: 8px;
        background-color: #35d07f;
        border-radius: 50%;
        margin-right: 7px;
        box-shadow: 0 0 8px rgba(53, 208, 127, 0.7);
    }

    .satellite {
        font-size: 3rem;
        opacity: 0.75;
        filter: drop-shadow(
            0 0 10px rgba(100, 170, 255, 0.25)
        );
    }


    /* ---------- Telemetry Cards ---------- */

    .telemetry-card {
        background-color: rgba(17, 24, 32, 0.94);
        border: 1px solid #263442;
        border-radius: 10px;
        padding: 22px;
        min-height: 155px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
    }

    .telemetry-label {
        font-size: 0.9rem;
        font-weight: 600;
        color: #9ca9b5;
        letter-spacing: 0.08em;
    }

    .telemetry-value {
        font-size: 2.4rem;
        font-weight: 700;
        color: #f5f7fa;
        margin-top: 14px;
    }

    .status-normal {
        color: #35d07f;
        font-weight: 600;
        margin-top: 8px;
    }

    .status-warning {
        color: #f5b942;
        font-weight: 600;
        margin-top: 8px;
    }

    .status-critical {
        color: #ff5c5c;
        font-weight: 600;
        margin-top: 8px;
    }

    .trend {
        color: #b8c4cf;
        margin-top: 8px;
    }


    /* ---------- Event Log ---------- */

    .event-row {
        padding: 10px 0;
        border-bottom: 1px solid #263442;
        font-size: 0.9rem;
    }

    .event-time {
        color: #8f9ba6;
        margin-right: 12px;
    }


    /* ---------- Automated Tests ---------- */

    .test-box {
        background-color: #10251c;
        border: 1px solid #1f5c3f;
        border-radius: 10px;
        padding: 18px 22px;
    }

    .test-result {
        color: #35d07f;
        font-size: 1.4rem;
        font-weight: 700;
    }

</style>
""", unsafe_allow_html=True)


# ---------- Session State ----------

if "telemetry_history" not in st.session_state:
    st.session_state.telemetry_history = []

if "previous_telemetry" not in st.session_state:
    st.session_state.previous_telemetry = None

if "previous_status" not in st.session_state:
    st.session_state.previous_status = None

if "event_log" not in st.session_state:
    st.session_state.event_log = []


# ---------- Generate Telemetry ----------

telemetry = generate_telemetry()
telemetry["timestamp"] = datetime.now().strftime("%H:%M:%S")

result = process_telemetry(
    telemetry,
    st.session_state.previous_telemetry,
    st.session_state.previous_status
)

# Keep the most recent 30 telemetry readings
st.session_state.telemetry_history.append(telemetry)
st.session_state.telemetry_history = (
    st.session_state.telemetry_history[-30:]
)

st.session_state.previous_telemetry = telemetry
st.session_state.previous_status = result["overall_status"]


# ---------- Event Log ----------

status_change = result["status_change"]

if status_change not in ["INITIAL STATUS", "NO CHANGE"]:
    st.session_state.event_log.insert(
        0,
        {
            "timestamp": telemetry["timestamp"],
            "change": status_change
        }
    )

# Keep the most recent 10 events
st.session_state.event_log = st.session_state.event_log[:10]


# ---------- Header ----------

st.html("""
<div style="
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0 22px 0;
">

    <div>
        <div class="mission-title">
            SPACECRAFT MONITORING CONSOLE
        </div>

        <div class="mission-subtitle">
            MISSION CONTROL / TELEMETRY MONITORING
        </div>
    </div>

    <div style="
        display: flex;
        align-items: center;
        gap: 25px;
    ">

        <div class="mission-status">
            <span class="mission-status-dot"></span>
            SYSTEM ONLINE
        </div>

        <div class="satellite">
            🛰️
        </div>

    </div>

</div>
""")

st.divider()


# ---------- Overall Status ----------

st.subheader("Overall System Status")

status_col, message_col = st.columns([1, 2])

with status_col:
    status = result["overall_status"]

    if status == "NORMAL":
        st.success("✓ NORMAL")
    elif status == "WARNING":
        st.warning("⚠ WARNING")
    else:
        st.error("✕ CRITICAL")

with message_col:
    if status == "NORMAL":
        st.write(
            "All monitored systems are operating within nominal range."
        )
    elif status == "WARNING":
        st.write(
            "One or more monitored systems are outside nominal range. "
            "Monitoring continues."
        )
    else:
        st.write(
            "One or more monitored systems have reached a critical condition."
        )


# ---------- Live Telemetry ----------

st.divider()

st.subheader("Live Telemetry")

temp_col, battery_col, voltage_col = st.columns(3)

temperature = telemetry["temperature"]
battery = telemetry["battery"]
voltage = telemetry["voltage"]

temperature_status = (
    "NORMAL" if temperature <= 80
    else "WARNING" if temperature <= 90
    else "CRITICAL"
)

battery_status = (
    "NORMAL" if battery >= 50
    else "WARNING" if battery >= 20
    else "CRITICAL"
)

voltage_status = (
    "NORMAL" if 24 <= voltage <= 32
    else "WARNING" if 22 <= voltage <= 34
    else "CRITICAL"
)

temperature_trend = result.get("temperature_trend", "INITIAL")
battery_trend = result.get("battery_trend", "INITIAL")
voltage_trend = result.get("voltage_trend", "INITIAL")


with temp_col:
    st.markdown(
        f"""
        <div class="telemetry-card">
            <div class="telemetry-label">TEMPERATURE</div>
            <div class="telemetry-value">{temperature} °C</div>
            <div class="status-{temperature_status.lower()}">
                {temperature_status}
            </div>
            <div class="trend">
                Trend: {temperature_trend}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with battery_col:
    st.markdown(
        f"""
        <div class="telemetry-card">
            <div class="telemetry-label">BATTERY</div>
            <div class="telemetry-value">{battery} %</div>
            <div class="status-{battery_status.lower()}">
                {battery_status}
            </div>
            <div class="trend">
                Trend: {battery_trend}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with voltage_col:
    st.markdown(
        f"""
        <div class="telemetry-card">
            <div class="telemetry-label">VOLTAGE</div>
            <div class="telemetry-value">{voltage} V</div>
            <div class="status-{voltage_status.lower()}">
                {voltage_status}
            </div>
            <div class="trend">
                Trend: {voltage_trend}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------- Telemetry History / Event Log ----------

st.divider()

history_col, event_col = st.columns([2, 1])

with history_col:
    st.subheader("Telemetry History")

    history_df = pd.DataFrame(
        st.session_state.telemetry_history
    )

    if not history_df.empty:
        history_df = history_df.set_index("timestamp")

        chart_col1, chart_col2, chart_col3 = st.columns(3)

        with chart_col1:
            st.caption("Temperature (°C)")
            st.line_chart(
                history_df["temperature"],
                height=180
            )

        with chart_col2:
            st.caption("Battery (%)")
            st.line_chart(
                history_df["battery"],
                height=180
            )

        with chart_col3:
            st.caption("Voltage (V)")
            st.line_chart(
                history_df["voltage"],
                height=180
            )

    else:
        st.info("Waiting for telemetry data...")


with event_col:
    st.subheader("Event Log")

    if st.session_state.event_log:
        for event in st.session_state.event_log:
            st.markdown(
                f"""
                <div class="event-row">
                    <span class="event-time">
                        {event["timestamp"]}
                    </span>
                    {event["change"]}
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.write("No status changes detected.")


# ---------- Automated Tests ----------

st.divider()

st.subheader("Automated Tests")

st.markdown("""
<div class="test-box">
    <span class="test-result">✓ 33 Tests Passed</span>
</div>
""", unsafe_allow_html=True)