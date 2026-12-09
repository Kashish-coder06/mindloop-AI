import json
import os
import math
import random
from datetime import datetime, timedelta

DATA_FILE = os.path.join(os.path.dirname(__file__), "mindloop_data.json")

DEFAULT_STATE = {
    "user_name": "Kashish",
    "onboarding_completed": True,
    "current_screen": "dashboard",  # splash, welcome, select_apps, permissions, mode_select, limit_setup, dashboard, floating_widget, ai_warning, break_screen, insights, goals, settings
    "monitored_apps": {
        "Instagram (Reels)": {"enabled": True, "icon": "📸", "color": "#E1306C"},
        "YouTube (Shorts)": {"enabled": True, "icon": "▶️", "color": "#FF0000"},
        "Facebook (Reels)": {"enabled": False, "icon": "👥", "color": "#1877F2"},
        "TikTok (Shorts)": {"enabled": True, "icon": "🎵", "color": "#000000"}
    },
    "permissions": {
        "usage_access": True,
        "display_over_apps": True,
        "notifications": True
    },
    "mode": "Awareness Mode", # or "Limit Mode"
    "limits": {
        "daily_time_limit_min": 45,
        "reel_limit": 100,
        "break_duration_min": 5,
        "strict_mode": False
    },
    "active_session": {
        "is_active": True,
        "app_name": "Instagram (Reels)",
        "start_time": None,
        "elapsed_seconds": 522, # 08:42
        "reels_count": 18,
        "limit_reels": 20,
        "ai_warning_triggered": False
    },
    "today_stats": {
        "scroll_time_min": 32,
        "reels_count": 145,
        "breaks_count": 3,
        "daily_goal_time_min": 45,
        "daily_goal_reels": 100,
        "streak_days": 3,
        "ai_status": "Active"
    },
    "history": [
        {"time": "09:15 AM", "app": "Instagram", "duration": "12m", "reels": 38, "status": "Normal"},
        {"time": "01:30 PM", "app": "YouTube", "duration": "10m", "reels": 25, "status": "Normal"},
        {"time": "05:45 PM", "app": "TikTok", "duration": "10m", "reels": 32, "status": "Break Taken"},
        {"time": "09:20 PM", "app": "Instagram", "duration": "8m", "reels": 18, "status": "In Progress"}
    ],
    "settings": {
        "ai_assistant_enabled": True,
        "notifications_enabled": True,
        "warning_frequency": "Standard (Context-Aware)",
        "overlay_transparency": 90,
        "pause_monitoring": False
    }
}

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_STATE)
        return DEFAULT_STATE
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return DEFAULT_STATE

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def predict_risk(session_duration_sec, reels_count, hour_of_day, daily_time_min):
    """
    On-device ML predictor logic (derived from Logistic Regression / Decision Tree coefficients)
    Returns: risk_score (0.0 to 1.0), risk_level ('Low', 'Moderate', 'High'), reason
    """
    # Weight features
    rate = reels_count / max(session_duration_sec / 60.0, 1.0)
    hour_risk = 1.4 if (hour_of_day >= 21 or hour_of_day <= 1) else (1.1 if hour_of_day >= 18 else 0.8)
    duration_factor = session_duration_sec / 600.0 # 10 mins baseline
    daily_load = daily_time_min / 45.0
    
    score = 1.0 / (1.0 + math.exp(-(0.4 * duration_factor + 0.3 * (rate / 2.5) + 0.5 * hour_risk + 0.3 * daily_load - 1.8)))
    score = max(0.01, min(0.99, score))
    
    if score >= 0.70:
        level = "High"
        reason = "You usually scroll longer at this time (night peak) with high swipe velocity."
    elif score >= 0.40:
        level = "Moderate"
        reason = "Session length approaching typical fatigue threshold."
    else:
        level = "Low"
        reason = "Pacing is mindful and within intended session baseline."
        
    return round(score, 2), level, reason
