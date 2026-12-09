import streamlit as st
from data_store import load_data, save_data, predict_risk

st.set_page_config(
    page_title="MINDLOOP AI - Mobile Flow",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom High-Fidelity CSS matching image design exactly
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
    
    * {
        font-family: 'Plus Jakarta Sans', -apple-system, sans-serif !important;
        box-sizing: border-box;
    }
    
    .stApp {
        background-color: #f0eefb;
    }
    
    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 3rem !important;
        padding-left: 0.6rem !important;
        padding-right: 0.6rem !important;
        max-width: 420px !important;
        margin: 0 auto !important;
    }
    
    /* Phone Mockup Frame */
    .phone-container {
        background: #ffffff;
        border-radius: 42px;
        box-shadow: 0 15px 40px rgba(108, 92, 231, 0.18), 0 0 0 7px #1c1833;
        overflow: hidden;
        border: 2px solid #332d56;
        min-height: 740px;
        display: flex;
        flex-direction: column;
        position: relative;
    }
    
    /* Top Status Bar */
    .status-bar {
        height: 38px;
        padding: 8px 22px 0 22px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 11px;
        font-weight: 800;
        color: #1a1a24;
        background: transparent;
        z-index: 50;
    }
    
    .dynamic-island {
        width: 82px;
        height: 18px;
        background: #000000;
        border-radius: 20px;
    }
    
    .screen-body {
        padding: 14px 18px 24px 18px;
        flex: 1;
        display: flex;
        flex-direction: column;
    }
    
    /* Bottom Navigation Bar */
    .phone-nav-bar {
        height: 60px;
        background: #ffffff;
        border-top: 1px solid #f1f0f8;
        display: flex;
        justify-content: space-around;
        align-items: center;
        padding-bottom: 8px;
    }
    
    .nav-item {
        display: flex;
        flex-direction: column;
        align-items: center;
        font-size: 10px;
        font-weight: 700;
        color: #8c89a4;
        cursor: pointer;
    }
    
    .nav-item.active {
        color: #6c5ce7;
    }
    
    /* Typography & Cards */
    .title-large {
        font-size: 26px;
        font-weight: 900;
        color: #1a1638;
        line-height: 1.15;
        text-align: center;
    }
    
    .subtitle-text {
        font-size: 13px;
        color: #797693;
        text-align: center;
        margin-top: 6px;
        line-height: 1.4;
    }
    
    .pill-card {
        background: #ffffff;
        border: 1px solid #f0eef9;
        border-radius: 20px;
        padding: 14px;
        box-shadow: 0 4px 16px rgba(110, 89, 230, 0.05);
        margin-bottom: 10px;
    }
    
    /* Buttons */
    .stButton > button {
        border-radius: 26px !important;
        font-weight: 800 !important;
        font-size: 15px !important;
        padding: 0.65rem 1.2rem !important;
        border: none !important;
        background: linear-gradient(135deg, #6c5ce7 0%, #5843e4 100%) !important;
        color: white !important;
        box-shadow: 0 6px 18px rgba(108, 92, 231, 0.35) !important;
    }
    
    /* Cute Brain Character Placeholder */
    .brain-avatar {
        width: 100px;
        height: 100px;
        margin: 10px auto;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 64px;
        background: radial-gradient(circle, #fce4ec 0%, #f8bbd0 100%);
        border-radius: 50%;
        box-shadow: 0 8px 20px rgba(233, 30, 99, 0.15);
    }

    @keyframes spin {
        to {
            transform: rotate(360deg);
        }
    }
</style>
""", unsafe_allow_html=True)

# Load data state
if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data

# Top Screen Selector Bar
screens_list = [
    "1. Splash Screen",
    "2. Welcome / Onboarding",
    "3. Select Apps",
    "4. Permissions",
    "5. Mode Selection",
    "6. Limit Setup",
    "7. Main Dashboard",
    "8. Floating Widget (Reel)",
    "9. AI Smart Warning",
    "10. Break Screen",
    "11. Insights",
    "12. Goals",
    "13. Settings"
]

if "screen_step" not in st.session_state:
    st.session_state.screen_step = 6 # Default to Dashboard

st.markdown("<div style='text-align: center; margin-bottom: 4px; font-weight: 800; color: #5843e4; font-size: 14px;'>🧠 MINDLOOP AI · 13 FLOW SCREENS</div>", unsafe_allow_html=True)

selected_screen = st.selectbox(
    "Choose Screen",
    screens_list,
    index=st.session_state.screen_step,
    label_visibility="collapsed"
)
st.session_state.screen_step = screens_list.index(selected_screen)
step = st.session_state.screen_step

# ----------------- PHONE CHASSIS WRAPPER -----------------
st.markdown("""
<div class='phone-container'>
    <div class='status-bar'>
        <span>9:41</span>
        <div class='dynamic-island'></div>
        <span>📶 🔋</span>
    </div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 1. SPLASH SCREEN
# -------------------------------------------------------------
if step == 0:
    st.markdown("""
    <div class='screen-body' style='background: linear-gradient(180deg, #7b68ee 0%, #3d2c8d 100%); color: white; justify-content: center; align-items: center; text-align: center;'>
        <div class='brain-avatar' style='width: 120px; height: 120px; font-size: 80px; margin-bottom: 16px; background: #ffeaa7;'>
            🧠
        </div>
        <div style='font-size: 28px; font-weight: 900; letter-spacing: -0.5px; margin-bottom: 4px;'>MINDLOOP AI</div>
        <div style='font-size: 13px; color: #ddd6fe; margin-bottom: 40px;'>Break the Loop. Reclaim Your Time.</div>
        
        <div style='width: 32px; height: 32px; border: 3px solid rgba(255,255,255,0.3); border-top: 3px solid #ffffff; border-radius: 50%; animation: spin 1s infinite;'></div>
        <div style='font-size: 12px; color: #c4b5fd; margin-top: 14px;'>Loading...</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Continue ➡️", width="stretch"):
        st.session_state.screen_step = 1
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 2. WELCOME / ONBOARDING
# -------------------------------------------------------------
elif step == 1:
    st.markdown("""
    <div class='screen-body'>
        <div style='display: flex; justify-content: flex-start;'><span style='font-size: 18px;'>←</span></div>
        <div class='title-large' style='margin-top: 10px;'>Take back<br/>your time!</div>
        <div class='subtitle-text'>MINDLOOP AI helps you stay aware and build healthier digital habits.</div>
        
        <div class='brain-avatar' style='margin: 20px auto;'>
            🧠
        </div>
        
        <div class='pill-card' style='display: flex; align-items: center; gap: 12px;'>
            <div style='font-size: 24px; background: #fdf2f8; padding: 8px; border-radius: 12px;'>🌸</div>
            <div>
                <div style='font-weight: 800; font-size: 13px; color: #1e1b2e;'>AI-Powered Insights</div>
                <div style='font-size: 11px; color: #8395a7;'>Personalized non-intrusive warnings.</div>
            </div>
        </div>
        
        <div class='pill-card' style='display: flex; align-items: center; gap: 12px;'>
            <div style='font-size: 24px; background: #eff6ff; padding: 8px; border-radius: 12px;'>⏱️</div>
            <div>
                <div style='font-weight: 800; font-size: 13px; color: #1e1b2e;'>Smart Time Awareness</div>
                <div style='font-size: 11px; color: #8395a7;'>Visible counters while scrolling.</div>
            </div>
        </div>
        
        <div class='pill-card' style='display: flex; align-items: center; gap: 12px;'>
            <div style='font-size: 24px; background: #ecfdf5; padding: 8px; border-radius: 12px;'>🛡️</div>
            <div>
                <div style='font-weight: 800; font-size: 13px; color: #1e1b2e;'>You Stay in Control</div>
                <div style='font-size: 11px; color: #8395a7;'>100% on-device & private.</div>
            </div>
        </div>
        
        <div style='text-align: center; margin-top: auto; padding-top: 10px;'>
            <span style='color: #6c5ce7; font-size: 20px;'>● ○ ○</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Get Started ➔", width="stretch"):
        st.session_state.screen_step = 2
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 3. SELECT APPS
# -------------------------------------------------------------
elif step == 2:
    st.markdown("""
    <div class='screen-body'>
        <div class='title-large' style='margin-top: 8px;'>Choose Apps<br/>to Monitor</div>
        <div class='subtitle-text'>Select the platforms where you want to track reels.</div>
        <div style='margin-top: 20px;'>
    """, unsafe_allow_html=True)
    
    apps = [
        ("Instagram", "(Reels)", "📸", True),
        ("YouTube", "(Shorts)", "▶️", True),
        ("Facebook", "(Reels)", "👥", False),
        ("TikTok", "(Shorts)", "🎵", True)
    ]
    for name, sub, icon, default in apps:
        col_t1, col_t2 = st.columns([4, 1])
        with col_t1:
            st.markdown(f"**{icon} {name}** <span style='color: #999; font-size: 11px;'>{sub}</span>", unsafe_allow_html=True)
        with col_t2:
            st.checkbox(
                f"Monitor {name}",
                value=default,
                key=f"sel_{name}",
                label_visibility="collapsed",
            )
        st.markdown("<hr style='margin: 4px 0 10px 0; border: none; border-top: 1px solid #f2f1f9;'>", unsafe_allow_html=True)
        
    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Continue ➔", width="stretch"):
        st.session_state.screen_step = 3
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 4. PERMISSIONS
# -------------------------------------------------------------
elif step == 3:
    st.markdown("""
    <div class='screen-body' style='text-align: center;'>
        <div style='font-size: 52px; margin-bottom: 6px;'>🛡️</div>
        <div class='title-large'>Allow Permissions</div>
        <div class='subtitle-text'>MINDLOOP needs these permissions to work properly.</div>
        <div style='margin-top: 20px; text-align: left;'>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
        <div style='display: flex; align-items: center; gap: 10px;'>
            <span style='font-size: 20px;'>📊</span>
            <div><b style='font-size: 13px;'>Usage Access</b><br/><span style='font-size: 11px; color:#888;'>Track activity</span></div>
        </div>
        <span style='color: #00b894; font-size: 18px;'>✔</span>
    </div>
    
    <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
        <div style='display: flex; align-items: center; gap: 10px;'>
            <span style='font-size: 20px;'>🪟</span>
            <div><b style='font-size: 13px;'>Display Over Apps</b><br/><span style='font-size: 11px; color:#888;'>Show widget</span></div>
        </div>
        <span style='color: #00b894; font-size: 18px;'>✔</span>
    </div>
    
    <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
        <div style='display: flex; align-items: center; gap: 10px;'>
            <span style='font-size: 20px;'>🔔</span>
            <div><b style='font-size: 13px;'>Notifications</b><br/><span style='font-size: 11px; color:#888;'>Send alerts</span></div>
        </div>
        <span style='color: #00b894; font-size: 18px;'>✔</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div style='text-align: center; margin-top: 10px; font-size: 11px; color: #5843e4; font-weight: 700;'>Learn More</div>
    </div></div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Grant Permissions ➔", width="stretch"):
        st.session_state.screen_step = 4
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 5. MODE SELECTION
# -------------------------------------------------------------
elif step == 4:
    st.markdown("""
    <div class='screen-body'>
        <div class='brain-avatar' style='width: 80px; height: 80px; font-size: 50px; margin: 10px auto;'>
            🧠
        </div>
        <div class='title-large'>Choose Your Mode</div>
        <div style='margin-top: 20px;'>
    """, unsafe_allow_html=True)
    
    mode_pick = st.radio(
        "Choose Mode",
        ["Awareness Mode", "Limit Mode"],
        label_visibility="collapsed"
    )
    
    if mode_pick == "Awareness Mode":
        st.markdown("""
        <div class='pill-card' style='border: 2px solid #6c5ce7; background: #fbfbfe; padding: 16px;'>
            <div style='display: flex; align-items: center; justify-content: space-between;'>
                <div style='display: flex; align-items: center; gap: 10px;'>
                    <span style='font-size: 24px;'>👁️</span>
                    <div>
                        <div style='font-weight: 800; font-size: 14px; color: #1e1b2e;'>Awareness Mode</div>
                        <div style='font-size: 11px; color: #777;'>Track & get insights (no blocking)</div>
                    </div>
                </div>
                <span style='color: #6c5ce7; font-size: 18px;'>✔</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class='pill-card' style='border: 2px solid #00b894; background: #fbfbfe; padding: 16px;'>
            <div style='display: flex; align-items: center; justify-content: space-between;'>
                <div style='display: flex; align-items: center; gap: 10px;'>
                    <span style='font-size: 24px;'>🛡️</span>
                    <div>
                        <div style='font-weight: 800; font-size: 14px; color: #1e1b2e;'>Limit Mode</div>
                        <div style='font-size: 11px; color: #777;'>Set limits & take breaks</div>
                    </div>
                </div>
                <span style='color: #00b894; font-size: 18px;'>✔</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Continue ➔", width="stretch"):
        st.session_state.screen_step = 5
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 6. LIMIT SETUP
# -------------------------------------------------------------
elif step == 5:
    st.markdown("""
    <div class='screen-body'>
        <div class='title-large' style='margin-top: 6px;'>Set Your Limits</div>
        <div style='margin-top: 18px;'>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class='pill-card'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 8px;'>
                <span>⏱️</span> <b style='font-size: 13px;'>Daily Time Limit</b>
            </div>
            <span style='font-weight: 800; color: #6c5ce7;'>45 min</span>
        </div>
    </div>
    
    <div class='pill-card'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 8px;'>
                <span>🎬</span> <b style='font-size: 13px;'>Reel Limit</b>
            </div>
            <span style='font-weight: 800; color: #6c5ce7;'>100 reels ›</span>
        </div>
    </div>
    
    <div class='pill-card'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 8px;'>
                <span>☕</span> <b style='font-size: 13px;'>Break Duration</b>
            </div>
            <span style='font-weight: 800; color: #6c5ce7;'>5 min ›</span>
        </div>
    </div>
    
    <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
        <div>
            <b style='font-size: 13px;'>Strict Mode</b><br/>
            <span style='font-size: 10px; color: #888;'>Block after limit</span>
        </div>
        <span style='font-size: 24px; color: #6c5ce7;'>🔘</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Save Settings ➔", width="stretch"):
        st.session_state.screen_step = 6
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 7. MAIN DASHBOARD (EXACT TO IMAGE SCREEN 7)
# -------------------------------------------------------------
elif step == 6:
    st.markdown("""
    <div class='screen-body'>
        <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;'>
            <span style='font-size: 18px;'>☰</span>
            <span style='font-size: 22px;'>👑</span>
        </div>
        
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div>
                <h3 style='margin: 0; font-size: 20px; font-weight: 900; color: #1e1b2e;'>Good Evening,<br/>Kashish! 👋</h3>
            </div>
            <div class='brain-avatar' style='width: 55px; height: 55px; font-size: 32px; margin: 0;'>🧠</div>
        </div>
        
        <!-- Hero Card (Exact Image Match with Circular Gauge) -->
        <div class='pill-card' style='background: #ffffff; border-radius: 24px; padding: 18px; margin-top: 14px; position: relative;'>
            <div style='display: flex; justify-content: space-between;'>
                <div>
                    <div style='font-size: 11px; color: #8c89a4; font-weight: 700;'>Today's Scroll Time</div>
                    <div style='font-size: 36px; font-weight: 900; color: #1e1b2e; margin: 4px 0;'>32 min</div>
                    <div style='font-size: 11px; color: #6c5ce7; font-weight: 700;'>60% of daily goal</div>
                </div>
                <div style='width: 70px; height: 70px; border-radius: 50%; border: 6px solid #e0e7ff; border-top: 6px solid #00b894; display: flex; align-items: center; justify-content: center; font-size: 16px;'>
                    💚
                </div>
            </div>
        </div>
        
        <!-- Two Stat Boxes -->
        <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 8px;'>
            <div class='pill-card' style='text-align: center; padding: 14px;'>
                <div style='font-size: 20px;'>🎬</div>
                <div style='font-size: 22px; font-weight: 900; color: #1e1b2e;'>145</div>
                <div style='font-size: 11px; color: #8c89a4;'>Reels</div>
            </div>
            <div class='pill-card' style='text-align: center; padding: 14px;'>
                <div style='font-size: 20px;'>☕</div>
                <div style='font-size: 22px; font-weight: 900; color: #1e1b2e;'>3</div>
                <div style='font-size: 11px; color: #8c89a4;'>Breaks</div>
            </div>
        </div>
        
        <!-- AI Insight Banner -->
        <div class='pill-card' style='background: #fbf9ff; border: 1px solid #ebdfff; display: flex; justify-content: space-between; align-items: center; padding: 12px 16px;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span style='font-size: 22px;'>💡</span>
                <div>
                    <div style='font-weight: 800; font-size: 12px; color: #5843e4;'>AI Insight</div>
                    <div style='font-size: 11px; color: #777;'>You're scrolling more than usual at this time.</div>
                </div>
            </div>
            <span style='color: #5843e4;'>➔</span>
        </div>
        
        <!-- Green Monitoring Status Pill -->
        <div style='background: #e6f9f0; border: 1px solid #b7f4d3; border-radius: 20px; padding: 8px 14px; text-align: center; color: #00b894; font-weight: 800; font-size: 12px; margin-top: 8px;'>
            ● Monitoring: Active
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------
# 8. FLOATING WIDGET (ACTIVE REEL - EXACT IMAGE SCREEN 8)
# -------------------------------------------------------------
elif step == 7:
    st.markdown("""
    <div class='screen-body' style='padding: 0; background: #000000; height: 640px; position: relative;'>
        <!-- Reel simulated content -->
        <div style='height: 100%; display: flex; flex-direction: column; justify-content: space-between; padding: 16px; background: linear-gradient(180deg, rgba(0,0,0,0.6) 0%, rgba(0,0,0,0.9) 100%); color: white;'>
            <div style='display: flex; justify-content: space-between; align-items: center;'>
                <span>☰</span>
                <span style='font-weight: 800;'>Reels</span>
                <span>📷</span>
            </div>
            
            <!-- FLOATING WIDGET -->
            <div style='background: rgba(30, 27, 46, 0.92); border-radius: 18px; padding: 14px; border: 1px solid rgba(255,255,255,0.18); box-shadow: 0 10px 30px rgba(0,0,0,0.6);'>
                <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;'>
                    <div style='font-size: 12px; font-weight: 900; color: #a29bfe; display: flex; align-items: center; gap: 4px;'>
                        🧠 MINDLOOP
                    </div>
                    <span>⚙️</span>
                </div>
                <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 8px; text-align: center;'>
                    <div style='background: rgba(0,0,0,0.3); padding: 6px; border-radius: 10px;'>
                        <div style='font-size: 10px; color: #aaa;'>Time</div>
                        <div style='font-size: 20px; font-weight: 900;'>08:42</div>
                    </div>
                    <div style='background: rgba(0,0,0,0.3); padding: 6px; border-radius: 10px;'>
                        <div style='font-size: 10px; color: #aaa;'>Reels</div>
                        <div style='font-size: 20px; font-weight: 900;'>18</div>
                    </div>
                </div>
                <div style='display: flex; justify-content: space-between; font-size: 10px; margin-top: 8px; color: #ddd;'>
                    <span>Limit: 20 reels</span>
                    <span>72%</span>
                </div>
            </div>
            
            <!-- Bottom reel details -->
            <div style='display: flex; justify-content: space-between; align-items: flex-end;'>
                <div>
                    <div style='font-weight: 800; font-size: 14px;'>@cute_kitten · Audio</div>
                    <div style='font-size: 12px; color: #ccc;'>Mindful scrolling assistant in action! 🐱</div>
                </div>
                <div style='text-align: center; font-size: 11px;'>
                    ❤️ 125K<br/><br/>
                    💬 2.1K<br/><br/>
                    ↗️ 4.8K
                </div>
            </div>
            
            <div style='display: flex; justify-content: space-around; padding-top: 8px; border-top: 1px solid #333;'>
                <span>🏠</span> <span>🔍</span> <span>➕</span> <span>🎬</span> <span>👤</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------
# 9. AI SMART WARNING (EXACT IMAGE SCREEN 9)
# -------------------------------------------------------------
elif step == 8:
    st.markdown("""
    <div class='screen-body' style='text-align: center; background: linear-gradient(180deg, #fbf9ff 0%, #ede7f6 100%);'>
        <div style='display: flex; justify-content: flex-start;'><span style='font-size: 18px;'>←</span></div>
        <div class='brain-avatar' style='width: 90px; height: 90px; font-size: 60px; margin: 15px auto;'>
            🎧🧠
        </div>
        <div style='font-size: 28px;'>❗</div>
        <div class='title-large'>Smart Pause</div>
        <div class='subtitle-text' style='font-size: 14px; padding: 0 10px; color: #444; margin-top: 12px;'>
            You usually scroll longer at this time. Want to take a 2-minute break?
        </div>
        
        <div style='margin-top: 30px;'>
    """, unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 10px 10px 10px;'>", unsafe_allow_html=True)
    if st.button("Take a Break", width="stretch"):
        st.session_state.screen_step = 9
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("""
        <div style='background: white; border: 1px solid #dcd6f7; border-radius: 26px; padding: 12px; text-align: center; font-weight: 800; color: #5843e4; font-size: 14px;'>
            Continue
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------
# 10. BREAK SCREEN (EXACT IMAGE SCREEN 10)
# -------------------------------------------------------------
elif step == 9:
    st.markdown("""
    <div class='screen-body' style='text-align: center; background: linear-gradient(180deg, #f0eefb 0%, #e0dbf8 100%);'>
        <div class='brain-avatar' style='width: 80px; height: 80px; font-size: 50px; margin: 10px auto;'>
            🧘‍♀️
        </div>
        <div class='title-large'>Time for a little break!</div>
        <div class='subtitle-text'>You've reached your limit.</div>
        
        <div class='pill-card' style='margin: 20px 0; padding: 20px; border-radius: 24px;'>
            <div style='font-size: 11px; color: #8c89a4; font-weight: 700;'>Break Remaining</div>
            <div style='font-size: 46px; font-weight: 900; color: #5843e4; margin: 6px 0;'>04:59</div>
        </div>
        
        <div style='font-size: 12px; font-weight: 700; color: #555; margin-bottom: 12px;'>Try something else:</div>
        <div style='display: flex; justify-content: space-around; margin-bottom: 25px;'>
            <div class='pill-card' style='padding: 10px 14px; text-align: center;'>🚶<br/><span style='font-size: 11px;'>Walk</span></div>
            <div class='pill-card' style='padding: 10px 14px; text-align: center;'>💧<br/><span style='font-size: 11px;'>Drink Water</span></div>
            <div class='pill-card' style='padding: 10px 14px; text-align: center;'>🧘<br/><span style='font-size: 11px;'>Relax</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Back to My Day", width="stretch"):
        st.session_state.screen_step = 6
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 11. INSIGHTS (EXACT IMAGE SCREEN 11)
# -------------------------------------------------------------
elif step == 10:
    st.markdown("""
    <div class='screen-body'>
        <div style='display: flex; justify-content: flex-start;'><span style='font-size: 18px;'>←</span></div>
        <div class='title-large' style='text-align: left;'>Your Insights</div>
        
        <div style='display: flex; justify-content: center; gap: 20px; font-size: 12px; font-weight: 800; margin: 12px 0;'>
            <span style='color: #5843e4; border-bottom: 2px solid #5843e4; padding-bottom: 2px;'>Week</span>
            <span style='color: #8c89a4;'>Month</span>
        </div>
        
        <div class='pill-card' style='padding: 16px 10px; margin-top: 10px;'>
            <div style='display: flex; justify-content: space-around; align-items: flex-end; height: 90px;'>
                <div style='text-align: center;'><div style='height: 35px; width: 14px; background: #c4b5fd; border-radius: 4px;'></div><span style='font-size: 9px;'>Mon</span></div>
                <div style='text-align: center;'><div style='height: 45px; width: 14px; background: #c4b5fd; border-radius: 4px;'></div><span style='font-size: 9px;'>Tue</span></div>
                <div style='text-align: center;'><div style='height: 30px; width: 14px; background: #c4b5fd; border-radius: 4px;'></div><span style='font-size: 9px;'>Wed</span></div>
                <div style='text-align: center;'><div style='height: 60px; width: 14px; background: #c4b5fd; border-radius: 4px;'></div><span style='font-size: 9px;'>Thu</span></div>
                <div style='text-align: center;'><div style='height: 85px; width: 14px; background: #5843e4; border-radius: 4px;'></div><span style='font-size: 9px; font-weight: 800;'>Fri</span></div>
                <div style='text-align: center;'><div style='height: 70px; width: 14px; background: #c4b5fd; border-radius: 4px;'></div><span style='font-size: 9px;'>Sat</span></div>
                <div style='text-align: center;'><div style='height: 50px; width: 14px; background: #c4b5fd; border-radius: 4px;'></div><span style='font-size: 9px;'>Sun</span></div>
            </div>
        </div>
        
        <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 10px 0;'>
            <div class='pill-card' style='text-align: center; padding: 12px;'>
                <div style='font-size: 11px; color: #888;'>Total Time</div>
                <div style='font-size: 20px; font-weight: 900; color: #1e1b2e;'>5h 15m</div>
            </div>
            <div class='pill-card' style='text-align: center; padding: 12px;'>
                <div style='font-size: 11px; color: #888;'>Avg / Day</div>
                <div style='font-size: 20px; font-weight: 900; color: #1e1b2e;'>45 min</div>
            </div>
        </div>
        
        <div class='pill-card' style='background: #fff0f6; border: 1px solid #ffd6e7; display: flex; align-items: center; gap: 10px; padding: 12px;'>
            <span style='font-size: 20px;'>🧠</span>
            <div>
                <div style='font-weight: 800; font-size: 12px; color: #c41d7f;'>AI Pattern Detected</div>
                <div style='font-size: 11px; color: #777;'>You scroll more at 9 PM - 11 PM.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("View Details ➔", width="stretch"):
        st.session_state.screen_step = 11
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 12. GOALS (EXACT IMAGE SCREEN 12)
# -------------------------------------------------------------
elif step == 11:
    st.markdown("""
    <div class='screen-body'>
        <div style='display: flex; align-items: center; gap: 8px;'>
            <span style='font-size: 24px;'>🎯</span>
            <div class='title-large' style='text-align: left; font-size: 22px;'>My Goals</div>
        </div>
        
        <div class='pill-card' style='margin-top: 18px;'>
            <div style='display: flex; justify-content: space-between; align-items: center;'>
                <div>
                    <b style='font-size: 13px;'>Daily Goal (Time)</b><br/>
                    <span style='font-size: 18px; font-weight: 900; color: #5843e4;'>45 min</span>
                </div>
                <span>➔</span>
            </div>
        </div>
        
        <div class='pill-card'>
            <div style='display: flex; justify-content: space-between; align-items: center;'>
                <div>
                    <b style='font-size: 13px;'>Daily Goal (Reels)</b><br/>
                    <span style='font-size: 18px; font-weight: 900; color: #5843e4;'>100 reels</span>
                </div>
                <span>➔</span>
            </div>
        </div>
        
        <!-- Streak Card -->
        <div class='pill-card' style='background: linear-gradient(135deg, #ff7675 0%, #fab1a0 100%); color: white; display: flex; align-items: center; gap: 14px; padding: 18px;'>
            <div style='font-size: 32px;'>🔥</div>
            <div>
                <div style='font-size: 16px; font-weight: 900;'>3 Day Streak</div>
                <div style='font-size: 11px; opacity: 0.9;'>Keep it up!</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 20px 20px 20px;'>", unsafe_allow_html=True)
    if st.button("Update Goals ➔", width="stretch"):
        st.session_state.screen_step = 12
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------------------
# 13. SETTINGS (EXACT IMAGE SCREEN 13)
# -------------------------------------------------------------
elif step == 12:
    st.markdown("""
    <div class='screen-body'>
        <div style='display: flex; justify-content: flex-start;'><span style='font-size: 18px;'>←</span></div>
        <div class='title-large' style='text-align: left; margin-bottom: 14px;'>Settings</div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>⚙️</span>
                <div><b style='font-size: 13px;'>Monitoring Mode</b><br/><span style='font-size: 11px; color:#888;'>Awareness Mode</span></div>
            </div>
            <span>›</span>
        </div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>📱</span>
                <div><b style='font-size: 13px;'>Monitored Apps</b><br/><span style='font-size: 11px; color:#888;'>Instagram, YouTube</span></div>
            </div>
            <span>›</span>
        </div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>🤖</span>
                <div><b style='font-size: 13px;'>AI Assistant</b></div>
            </div>
            <span style='color: #5843e4; font-size: 20px;'>🔘</span>
        </div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>🔔</span>
                <div><b style='font-size: 13px;'>Notifications</b></div>
            </div>
            <span>›</span>
        </div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>🔒</span>
                <div><b style='font-size: 13px;'>Privacy & Data</b></div>
            </div>
            <span>›</span>
        </div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>🎨</span>
                <div><b style='font-size: 13px;'>Customize Widget</b></div>
            </div>
            <span>›</span>
        </div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>⏸️</span>
                <div><b style='font-size: 13px;'>Pause Monitoring</b></div>
            </div>
            <span>›</span>
        </div>
        
        <div class='pill-card' style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='display: flex; align-items: center; gap: 10px;'>
                <span>ℹ️</span>
                <div><b style='font-size: 13px;'>About MINDLOOP</b></div>
            </div>
            <span>›</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ----------------- BOTTOM NAVIGATION BAR (FIXED ON SCREENS 6 TO 13) -----------------
st.markdown("""
    <div class='phone-nav-bar'>
        <div class='nav-item active'>🏠<br/>Home</div>
        <div class='nav-item'>📊<br/>Insights</div>
        <div class='nav-item'>🎯<br/>Goals</div>
        <div class='nav-item'>⚙️<br/>Settings</div>
    </div>
</div>
""", unsafe_allow_html=True)
