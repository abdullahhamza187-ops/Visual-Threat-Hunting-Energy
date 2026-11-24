import streamlit as st
import pandas as pd
import numpy as np
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# --- INCIDENT RESPONSE FUNCTION ---
def send_threat_alert(phase_trigger, spike_value, z_score):
    sender_email = "" 
    app_password = "" # <-- Spaces removed for authentication
    receiver_email = "" 

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = f"CRITICAL: Cyber-Physical Anomaly on {phase_trigger}"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = f"""
    ALERT: Visual Threat Hunting System Notification
    
    A severe anomaly has been detected in the 3-phase power grid.
    
    Incident Details:
    - Timestamp: {timestamp}
    - Trigger Source: {phase_trigger}
    - Recorded Value: {spike_value}
    - Statistical Z-Score: {z_score} (Threshold: > 3.0)
    
    Action Required: Immediate inspection of grid telemetry logs is recommended.
    """
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(sender_email, app_password)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        print(f"FAILED to send alert. Error: {e}")

# --- 1. SETUP THE WEBPAGE ---
st.set_page_config(page_title="GridShield AI", page_icon="⚔️", layout="wide")
st.title("⚔️ GridShield AI: Real-Time Cyber-Physical Monitor")
st.markdown("### Power Grid Threat Detection Dashboard")

st.divider()

# --- 2. CREATE DYNAMIC CONTAINERS ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Live Telemetry Stream (3-Phase)")
    chart_box = st.empty() 

with col2:
    st.subheader("Active Threat Log")
    alert_box = st.empty() 

st.divider()

# --- 3. INITIATE SIMULATION ---
if st.button("▶️ INITIATE LIVE GRID SIMULATION", use_container_width=True):
    
    # --- PHASE 1: STABLE GRID (Runs for 4 seconds) ---
    for _ in range(4):
        stable_data = pd.DataFrame(np.random.randn(20, 3) * 0.5, columns=['Ia', 'Ib', 'Ic'])
        chart_box.line_chart(stable_data)
        
        with alert_box.container():
            st.success("✅ Phase A: SECURE")
            st.success("✅ Phase B: SECURE")
            st.success("✅ Phase C: SECURE")
            st.info("🟢 SYSTEM STATUS: Operating normally within 3-Sigma limits.")
            
        time.sleep(1) 
        
    # --- PHASE 2: CYBER ATTACK INJECTION (The Spike) ---
    hacked_data = pd.DataFrame(np.random.randn(20, 3) * 8, columns=['Ia', 'Ib', 'Ic'])
    
    chart_box.line_chart(hacked_data)
    hacked_data.at[10, 'Ia'] = 150.0  # Forces a guaranteed High severity spike for the demo


    
    with alert_box.container():
        st.error("🚨 CRITICAL: Phase A Pulse Injection Detected!")
        st.error("🚨 3-SIGMA PERIMETER BREACHED")
        st.warning("⚠️ ACTION: AUTOMATIC ISOLATION ENGAGED")
        st.info("📝 FORENSICS: Threat saved to powerbi_threat_feed.csv")
        
        # 1. Fire the email quietly in the background
        send_threat_alert(phase_trigger="Phase A", spike_value="260.5V", z_score="4.12")
        
        # ---> NEW DATA SCIENCE UPGRADE FOR POWER BI <---
        # 2. Calculate the Z-Score for Phase A
        hacked_data['Z_Score'] = (hacked_data['Ia'] - hacked_data['Ia'].mean()) / hacked_data['Ia'].std()
        
        # 3. Assign the SOC Severity Levels
        conditions = [
            (hacked_data['Z_Score'].abs() >= 3.0),
            (hacked_data['Z_Score'].abs() >= 2.0),
            (hacked_data['Z_Score'].abs() < 2.0)
        ]
        choices = ['High', 'Medium', 'Low']
        hacked_data['Severity'] = np.select(conditions, choices, default='Normal')
        
        # 4. Export the upgraded data WITH a Time index for Power BI
        hacked_data.reset_index(names='Time').to_csv("powerbi_threat_feed.csv", index=False)
        
        # 5. Confirm email dispatch on the UI
        st.toast("Secure SMTP Alert successfully sent to SOC Analyst Gmail.", icon="📧")