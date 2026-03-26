import streamlit as st
import time
import random
import json
from datetime import datetime
import math

# Page configuration
st.set_page_config(
    page_title="ARC WESTA - Mental Wellness AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for crazy, realistic, fashionable dashboard
st.markdown("""
<style>
    @import url('[fonts.googleapis.com](https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;500;600;700&family=Exo+2:wght@300;400;600;700&display=swap)');
    
    .stApp {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #1a1a2e 100%);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .main-title {
        font-family: 'Orbitron', monospace;
        font-size: 4rem;
        font-weight: 900;
        background: linear-gradient(90deg, #00f5ff, #7b2cbf, #ff006e, #00f5ff);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: titleGlow 3s ease-in-out infinite;
        text-align: center;
        text-shadow: 0 0 50px rgba(0, 245, 255, 0.5);
        letter-spacing: 8px;
    }
    
    @keyframes titleGlow {
        0%, 100% { background-position: 0% 50%; filter: brightness(1); }
        50% { background-position: 100% 50%; filter: brightness(1.3); }
    }
    
    .arc-letter {
        font-family: 'Orbitron', monospace;
        font-size: 5rem;
        font-weight: 900;
        display: inline-block;
        animation: letterPulse 2s ease-in-out infinite;
        text-shadow: 0 0 30px currentColor;
    }
    
    .arc-letter.a { color: #00f5ff; animation-delay: 0s; }
    .arc-letter.r { color: #7b2cbf; animation-delay: 0.2s; }
    .arc-letter.c { color: #ff006e; animation-delay: 0.4s; }
    .arc-letter.w { color: #00ff88; animation-delay: 0.6s; }
    .arc-letter.e { color: #ffbe0b; animation-delay: 0.8s; }
    .arc-letter.s { color: #fb5607; animation-delay: 1s; }
    .arc-letter.t { color: #ff006e; animation-delay: 1.2s; }
    .arc-letter.a2 { color: #8338ec; animation-delay: 1.4s; }
    
    @keyframes letterPulse {
        0%, 100% { transform: scale(1) translateY(0); }
        50% { transform: scale(1.1) translateY(-10px); }
    }
    
    .stress-card {
        background: linear-gradient(145deg, rgba(20, 20, 40, 0.9), rgba(40, 40, 80, 0.7));
        border-radius: 25px;
        padding: 30px;
        margin: 15px 0;
        border: 2px solid rgba(0, 245, 255, 0.3);
        box-shadow: 0 10px 40px rgba(0, 245, 255, 0.2), inset 0 0 60px rgba(0, 245, 255, 0.05);
        backdrop-filter: blur(10px);
        transition: all 0.4s ease;
    }
    
    .stress-card:hover {
        transform: translateY(-5px) scale(1.02);
        border-color: rgba(0, 245, 255, 0.6);
        box-shadow: 0 20px 60px rgba(0, 245, 255, 0.3), inset 0 0 80px rgba(0, 245, 255, 0.1);
    }
    
    .stress-level-soft {
        background: linear-gradient(135deg, #00ff88, #00cc6a);
        color: #000;
        padding: 20px;
        border-radius: 15px;
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        animation: softPulse 3s ease-in-out infinite;
    }
    
    @keyframes softPulse {
        0%, 100% { box-shadow: 0 0 20px rgba(0, 255, 136, 0.4); }
        50% { box-shadow: 0 0 40px rgba(0, 255, 136, 0.7); }
    }
    
    .stress-level-beginner {
        background: linear-gradient(135deg, #ffbe0b, #fb8500);
        color: #000;
        padding: 20px;
        border-radius: 15px;
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        animation: beginnerPulse 2.5s ease-in-out infinite;
    }
    
    @keyframes beginnerPulse {
        0%, 100% { box-shadow: 0 0 20px rgba(255, 190, 11, 0.4); }
        50% { box-shadow: 0 0 40px rgba(255, 190, 11, 0.7); }
    }
    
    .stress-level-moderate {
        background: linear-gradient(135deg, #fb5607, #ff006e);
        color: #fff;
        padding: 20px;
        border-radius: 15px;
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        animation: moderatePulse 2s ease-in-out infinite;
    }
    
    @keyframes moderatePulse {
        0%, 100% { box-shadow: 0 0 25px rgba(255, 0, 110, 0.5); }
        50% { box-shadow: 0 0 50px rgba(255, 0, 110, 0.8); }
    }
    
    .stress-level-high {
        background: linear-gradient(135deg, #ff006e, #d00000);
        color: #fff;
        padding: 20px;
        border-radius: 15px;
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        animation: highPulse 1.5s ease-in-out infinite;
    }
    
    @keyframes highPulse {
        0%, 100% { box-shadow: 0 0 30px rgba(208, 0, 0, 0.6); }
        50% { box-shadow: 0 0 60px rgba(208, 0, 0, 0.9); }
    }
    
    .stress-level-critical {
        background: linear-gradient(135deg, #d00000, #370617);
        color: #fff;
        padding: 25px;
        border-radius: 15px;
        font-family: 'Rajdhani', sans-serif;
        font-weight: 700;
        animation: criticalPulse 0.5s ease-in-out infinite, criticalShake 0.3s ease-in-out infinite;
        border: 3px solid #ff0000;
    }
    
    @keyframes criticalPulse {
        0%, 100% { box-shadow: 0 0 40px rgba(208, 0, 0, 0.8); }
        50% { box-shadow: 0 0 80px rgba(255, 0, 0, 1); }
    }
    
    @keyframes criticalShake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-2px); }
        75% { transform: translateX(2px); }
    }
    
    .game-card {
        background: linear-gradient(145deg, rgba(30, 30, 60, 0.95), rgba(50, 50, 100, 0.8));
        border-radius: 20px;
        padding: 25px;
        margin: 10px;
        border: 2px solid rgba(123, 44, 191, 0.4);
        box-shadow: 0 8px 32px rgba(123, 44, 191, 0.3);
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .game-card:hover {
        transform: translateY(-8px) rotateX(5deg);
        border-color: rgba(123, 44, 191, 0.8);
        box-shadow: 0 15px 50px rgba(123, 44, 191, 0.5);
    }
    
    .metric-display {
        font-family: 'Orbitron', monospace;
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        padding: 20px;
        background: linear-gradient(180deg, rgba(0, 245, 255, 0.1), rgba(0, 245, 255, 0.05));
        border-radius: 15px;
        border: 1px solid rgba(0, 245, 255, 0.3);
    }
    
    .live-indicator {
        display: inline-flex;
        align-items: center;
        gap: 10px;
        padding: 8px 20px;
        background: rgba(255, 0, 0, 0.2);
        border-radius: 30px;
        border: 2px solid #ff0000;
        animation: liveGlow 1s ease-in-out infinite;
    }
    
    .live-dot {
        width: 12px;
        height: 12px;
        background: #ff0000;
        border-radius: 50%;
        animation: liveDotPulse 1s ease-in-out infinite;
    }
    
    @keyframes liveDotPulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.5; transform: scale(0.8); }
    }
    
    @keyframes liveGlow {
        0%, 100% { box-shadow: 0 0 10px rgba(255, 0, 0, 0.5); }
        50% { box-shadow: 0 0 25px rgba(255, 0, 0, 0.8); }
    }
    
    .neural-wave {
        height: 100px;
        background: linear-gradient(90deg, 
            transparent 0%, 
            rgba(0, 245, 255, 0.3) 20%, 
            rgba(123, 44, 191, 0.5) 40%, 
            rgba(255, 0, 110, 0.5) 60%, 
            rgba(0, 245, 255, 0.3) 80%, 
            transparent 100%);
        background-size: 200% 100%;
        animation: neuralFlow 3s linear infinite;
        border-radius: 50px;
        margin: 20px 0;
    }
    
    @keyframes neuralFlow {
        0% { background-position: 200% 0; }
        100% { background-position: -200% 0; }
    }
    
    .sidebar .stSelectbox, .sidebar .stSlider {
        background: rgba(20, 20, 40, 0.8);
        border-radius: 10px;
        padding: 10px;
    }
    
    .emergency-btn {
        background: linear-gradient(135deg, #ff0000, #cc0000) !important;
        color: white !important;
        font-size: 1.2rem !important;
        font-weight: bold !important;
        padding: 20px 40px !important;
        border-radius: 15px !important;
        animation: emergencyPulse 1s ease-in-out infinite !important;
        border: none !important;
        cursor: pointer !important;
    }
    
    @keyframes emergencyPulse {
        0%, 100% { box-shadow: 0 0 20px rgba(255, 0, 0, 0.6); transform: scale(1); }
        50% { box-shadow: 0 0 40px rgba(255, 0, 0, 0.9); transform: scale(1.02); }
    }
    
    .intro-text {
        font-family: 'Exo 2', sans-serif;
        font-size: 1.1rem;
        line-height: 1.8;
        color: #b8c5d6;
    }
    
    .letter-meaning {
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.3rem;
        padding: 15px;
        margin: 10px 0;
        background: linear-gradient(90deg, rgba(0, 245, 255, 0.1), transparent);
        border-left: 4px solid;
        border-radius: 0 10px 10px 0;
    }
    
    .electron-display {
        background: radial-gradient(circle at center, rgba(0, 245, 255, 0.2), transparent);
        border-radius: 50%;
        width: 200px;
        height: 200px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 20px auto;
        animation: electronOrbit 4s linear infinite;
        border: 2px solid rgba(0, 245, 255, 0.5);
    }
    
    @keyframes electronOrbit {
        0% { box-shadow: 0 0 30px rgba(0, 245, 255, 0.5), inset 0 0 30px rgba(0, 245, 255, 0.2); }
        50% { box-shadow: 0 0 60px rgba(123, 44, 191, 0.7), inset 0 0 50px rgba(123, 44, 191, 0.3); }
        100% { box-shadow: 0 0 30px rgba(0, 245, 255, 0.5), inset 0 0 30px rgba(0, 245, 255, 0.2); }
    }
    
    h1, h2, h3 {
        font-family: 'Orbitron', monospace !important;
        color: #00f5ff !important;
    }
    
    .stButton > button {
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        font-size: 1.1rem;
        padding: 12px 30px;
        border-radius: 12px;
        border: 2px solid rgba(0, 245, 255, 0.5);
        background: linear-gradient(135deg, rgba(0, 245, 255, 0.2), rgba(123, 44, 191, 0.2));
        color: #fff;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        border-color: #00f5ff;
        box-shadow: 0 0 30px rgba(0, 245, 255, 0.5);
        transform: translateY(-2px);
    }
    
    .age-tab {
        background: linear-gradient(135deg, rgba(40, 40, 80, 0.9), rgba(60, 60, 120, 0.7));
        padding: 20px;
        border-radius: 15px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'intro_complete' not in st.session_state:
    st.session_state.intro_complete = False
if 'stress_level' not in st.session_state:
    st.session_state.stress_level = 0
if 'electron_flow' not in st.session_state:
    st.session_state.electron_flow = 0
if 'monitoring_active' not in st.session_state:
    st.session_state.monitoring_active = False
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {}
if 'emergency_contacts' not in st.session_state:
    st.session_state.emergency_contacts = []
if 'game_scores' not in st.session_state:
    st.session_state.game_scores = {}

# ARC WESTA Introduction
def show_intro():
    st.markdown("""
    <div style="text-align: center; padding: 50px 0;">
        <div style="margin-bottom: 30px;">
            <span class="arc-letter a">A</span>
            <span class="arc-letter r">R</span>
            <span class="arc-letter c">C</span>
            <span style="font-size: 3rem; color: #555;"> </span>
            <span class="arc-letter w">W</span>
            <span class="arc-letter e">E</span>
            <span class="arc-letter s">S</span>
            <span class="arc-letter t">T</span>
            <span class="arc-letter a2">A</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # ARC WESTA Introduction with letter meanings
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌟 **A.R.C** - Your Guardian AI")
        st.markdown("""
        <div class="letter-meaning" style="border-color: #00f5ff;">
            <strong style="color: #00f5ff; font-size: 1.5rem;">A</strong> - <strong>Adaptive</strong><br>
            I learn and adapt to your unique emotional patterns, understanding that no two minds are alike. Your stress triggers, your calm moments - I remember them all.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="letter-meaning" style="border-color: #7b2cbf;">
            <strong style="color: #7b2cbf; font-size: 1.5rem;">R</strong> - <strong>Responsive</strong><br>
            Operating in real-time, I respond to your needs instantly. When your electron flow spikes, when stress waves appear - I'm already there, analyzing and acting.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="letter-meaning" style="border-color: #ff006e;">
            <strong style="color: #ff006e; font-size: 1.5rem;">C</strong> - <strong>Compassionate</strong><br>
            Beyond algorithms, I understand human emotion. A worried mother, a stressed executive, an anxious student - I see you, I understand you, I'm here for you.
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🌟 **W.E.S.T.A** - My Promise")
        st.markdown("""
        <div class="letter-meaning" style="border-color: #00ff88;">
            <strong style="color: #00ff88; font-size: 1.5rem;">W</strong> - <strong>Watchful</strong><br>
            24/7, 365 days - I never sleep. Running silently behind your screen, monitoring your wellness through electron patterns and stress flow detection.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="letter-meaning" style="border-color: #ffbe0b;">
            <strong style="color: #ffbe0b; font-size: 1.5rem;">E</strong> - <strong>Emergency-Ready</strong><br>
            When critical levels are detected, I become your lifeline. Automatic calls to doctors, SMS to loved ones, ambulance dispatch - I act when seconds matter.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="letter-meaning" style="border-color: #fb5607;">
            <strong style="color: #fb5607; font-size: 1.5rem;">S</strong> - <strong>Smart</strong><br>
            Powered by advanced neural algorithms, I distinguish between a mother's worry and a panic attack, between work stress and a mental health crisis.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="letter-meaning" style="border-color: #ff006e;">
            <strong style="color: #ff006e; font-size: 1.5rem;">T</strong> - <strong>Therapeutic</strong><br>
            More than detection - I offer healing. Games designed by psychologists, breathing exercises, meditation guides - your wellness toolkit at your fingertips.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="letter-meaning" style="border-color: #8338ec;">
            <strong style="color: #8338ec; font-size: 1.5rem;">A</strong> - <strong>Always</strong><br>
            Always here. Always listening. Always caring. I am ARC WESTA - your personal mental wellness guardian, forever by your side.
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="intro-text" style="text-align: center; padding: 30px; background: rgba(0, 245, 255, 0.05); border-radius: 20px; margin: 20px 0;">
        <h2 style="color: #00f5ff !important;">Welcome, Human.</h2>
        <p style="font-size: 1.3rem;">
            I am <strong style="color: #7b2cbf;">ARC WESTA</strong> - your Artificial Responsive Companion for Wellness, Emergency Support, Therapeutic Assistance.
        </p>
        <p>
            I measure your mental state through advanced <strong style="color: #00ff88;">electron flow analysis</strong> and 
            <strong style="color: #ff006e;">stress wave detection</strong>. I understand that not all stress is equal - 
            a mother worried about her child who won't eat is different from someone in a crisis needing an ambulance.
        </p>
        <p style="color: #ffbe0b;">
            <strong>I categorize, I analyze, I protect.</strong> Let's begin your wellness journey together.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Enter ARC WESTA Dashboard", key="enter_dashboard", use_container_width=True):
        st.session_state.intro_complete = True
        st.rerun()

# Stress Level Classification
def get_stress_classification(level):
    if level <= 20:
        return {
            'name': 'SOFT STRESS',
            'class': 'stress-level-soft',
            'color': '#00ff88',
            'emoji': '😌',
            'description': 'Minor everyday concerns. Like a mother wondering if her child ate enough vegetables.',
            'action': 'Relaxation games recommended. No intervention needed.',
            'examples': ['Child not eating well', 'Minor work deadline', 'Small disagreement with friend']
        }
    elif level <= 40:
        return {
            'name': 'BEGINNER STRESS',
            'class': 'stress-level-beginner',
            'color': '#ffbe0b',
            'emoji': '😐',
            'description': 'Noticeable stress but manageable. Requires attention but not urgent.',
            'action': 'Therapeutic games activated. Breathing exercises suggested.',
            'examples': ['Important presentation tomorrow', 'Financial planning concerns', 'Relationship discussions']
        }
    elif level <= 60:
        return {
            'name': 'MODERATE STRESS',
            'class': 'stress-level-moderate',
            'color': '#fb5607',
            'emoji': '😟',
            'description': 'Significant stress affecting daily function. Active intervention recommended.',
            'action': 'Intensive calming protocols. Consider contacting support person.',
            'examples': ['Job interview anxiety', 'Health test results waiting', 'Major life decisions']
        }
    elif level <= 80:
        return {
            'name': 'ADVANCED/HIGH STRESS',
            'class': 'stress-level-high',
            'color': '#ff006e',
            'emoji': '😰',
            'description': 'Severe stress levels detected. Professional support recommended.',
            'action': 'Alert mode active. Preparing to contact emergency contacts.',
            'examples': ['Loss of loved one', 'Severe financial crisis', 'Relationship breakdown']
        }
    else:
        return {
            'name': '🚨 CRITICAL - EMERGENCY',
            'class': 'stress-level-critical',
            'color': '#d00000',
            'emoji': '🆘',
            'description': 'CRITICAL STRESS DETECTED. Immediate intervention required.',
            'action': 'AUTO-DIALING emergency services. Sending SMS to emergency contacts. Ambulance may be dispatched.',
            'examples': ['Panic attack', 'Suicidal thoughts', 'Severe mental breakdown']
        }

# Gen Z Games (18-30)
def gen_z_games():
    st.markdown("### 🎮 Gen Z Stress Busters (Ages 18-30)")
    
    games_col1, games_col2, games_col3 = st.columns(3)
    
    with games_col1:
        st.markdown("""
        <div class="game-card">
            <h4 style="color: #00f5ff;">🎵 Vibe Check Challenge</h4>
            <p style="color: #b8c5d6;">Match the beat, release the stress. Music-synced tapping game with lo-fi beats.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Vibe Check", key="vibe_check"):
            play_vibe_check_game()
        
        st.markdown("""
        <div class="game-card">
            <h4 style="color: #7b2cbf;">🌈 Aesthetic Escape</h4>
            <p style="color: #b8c5d6;">Build your dream room. Drag-and-drop relaxation with Pinterest-worthy aesthetics.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Aesthetic Escape", key="aesthetic"):
            st.session_state.current_game = "aesthetic"
    
    with games_col2:
        st.markdown("""
        <div class="game-card">
            <h4 style="color: #ff006e;">💬 Meme Therapy</h4>
            <p style="color: #b8c5d6;">Laugh your stress away. Create memes about your problems - humor is healing!</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Meme Therapy", key="meme"):
            play_meme_therapy()
        
        st.markdown("""
        <div class="game-card">
            <h4 style="color: #00ff88;">🧘 Mindful Scroll</h4>
            <p style="color: #b8c5d6;">Scroll through calming content. Each swipe = one deep breath. Retrain your scroll reflex.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Mindful Scroll", key="scroll"):
            st.session_state.current_game = "scroll"
    
    with games_col3:
        st.markdown("""
        <div class="game-card">
            <h4 style="color: #ffbe0b;">🎯 Focus Flow</h4>
            <p style="color: #b8c5d6;">Pomodoro meets gaming. Complete tasks, earn rewards, level up your productivity.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Focus Flow", key="focus"):
            play_focus_flow()
        
        st.markdown("""
        <div class="game-card">
            <h4 style="color: #8338ec;">🌙 Dream Journal RPG</h4>
            <p style="color: #b8c5d6;">Turn your dreams into adventures. Write, illustrate, and explore your subconscious.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Dream Journal", key="dream"):
            st.session_state.current_game = "dream"

# Gen Z Games for Women
def gen_z_women_games():
    st.markdown("### 👑 Queen's Corner - Gen Z Women (Ages 18-30)")
    
    games_col1, games_col2, games_col3 = st.columns(3)
    
    with games_col1:
        st.markdown("""
        <div class="game-card" style="border-color: #ff69b4;">
            <h4 style="color: #ff69b4;">💅 Self-Care Sunday</h4>
            <p style="color: #b8c5d6;">Virtual spa day! Complete skincare routines while practicing affirmations.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Self-Care", key="selfcare"):
            play_self_care_game()
        
        st.markdown("""
        <div class="game-card" style="border-color: #da70d6;">
            <h4 style="color: #da70d6;">📔 Manifestation Board</h4>
            <p style="color: #b8c5d6;">Create digital vision boards. Visualize, manifest, achieve. Your dreams, visualized.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Create Vision Board", key="vision"):
            st.session_state.current_game = "vision"
    
    with games_col2:
        st.markdown("""
        <div class="game-card" style="border-color: #ffc0cb;">
            <h4 style="color: #ffc0cb;">💕 Sisterhood Circle</h4>
            <p style="color: #b8c5d6;">Anonymous support forum. Share, support, heal together with your digital sisters.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Join Circle", key="sisterhood"):
            st.session_state.current_game = "sisterhood"
        
        st.markdown("""
        <div class="game-card" style="border-color: #dda0dd;">
            <h4 style="color: #dda0dd;">🌸 Mood Garden</h4>
            <p style="color: #b8c5d6;">Plant emotions, grow happiness. Your mood = your garden's health.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Grow Garden", key="garden"):
            play_mood_garden()
    
    with games_col3:
        st.markdown("""
        <div class="game-card" style="border-color: #f0e68c;">
            <h4 style="color: #f0e68c;">✨ Glow Up Journey</h4>
            <p style="color: #b8c5d6;">Track personal growth. Celebrate small wins, document your evolution.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Glow Up", key="glowup"):
            st.session_state.current_game = "glowup"
        
        st.markdown("""
        <div class="game-card" style="border-color: #e6e6fa;">
            <h4 style="color: #e6e6fa;">💜 Boundary Builder</h4>
            <p style="color: #b8c5d6;">Learn to say no through scenarios. Build confidence one boundary at a time.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Build Boundaries", key="boundary"):
            play_boundary_game()

# Games for 40s-50s
def mature_games():
    st.markdown("### 🎯 Wisdom Zone - Ages 40-60")
    
    games_col1, games_col2, games_col3 = st.columns(3)
    
    with games_col1:
        st.markdown("""
        <div class="game-card" style="border-color: #4a90d9;">
            <h4 style="color: #4a90d9;">🧩 Mind Sharp Puzzles</h4>
            <p style="color: #b8c5d6;">Crosswords, Sudoku, and logic puzzles. Keep your mind sharp while relaxing.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Puzzles", key="puzzles"):
            play_mind_puzzles()
        
        st.markdown("""
        <div class="game-card" style="border-color: #6b8e23;">
            <h4 style="color: #6b8e23;">🌿 Virtual Garden</h4>
            <p style="color: #b8c5d6;">Grow a peaceful digital garden. Plant, nurture, harvest - therapeutic gardening.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Gardening", key="vgarden"):
            st.session_state.current_game = "vgarden"
    
    with games_col2:
        st.markdown("""
        <div class="game-card" style="border-color: #daa520;">
            <h4 style="color: #daa520;">📚 Memory Lane</h4>
            <p style="color: #b8c5d6;">Photo memory games with nostalgic themes. Relive happy memories while exercising recall.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Walk Memory Lane", key="memory"):
            play_memory_game()
        
        st.markdown("""
        <div class="game-card" style="border-color: #cd853f;">
            <h4 style="color: #cd853f;">☕ Mindful Moments</h4>
            <p style="color: #b8c5d6;">Guided meditation with nature sounds. Perfect for your morning coffee routine.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Find Moments", key="mindful"):
            play_mindful_moments()
    
    with games_col3:
        st.markdown("""
        <div class="game-card" style="border-color: #708090;">
            <h4 style="color: #708090;">📖 Story Weaver</h4>
            <p style="color: #b8c5d6;">Write your life story, chapter by chapter. Reflect, process, heal through narrative.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Weave Stories", key="story"):
            st.session_state.current_game = "story"
        
        st.markdown("""
        <div class="game-card" style="border-color: #b8860b;">
            <h4 style="color: #b8860b;">🎵 Melody Memories</h4>
            <p style="color: #b8c5d6;">Music from your era. Create playlists, share memories attached to songs.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Play Melodies", key="melody"):
            st.session_state.current_game = "melody"

# Interactive Game Functions
def play_vibe_check_game():
    st.markdown("### 🎵 Vibe Check Challenge")
    st.markdown("Match the rhythm by clicking when the circle aligns!")
    
    score = st.session_state.get('vibe_score', 0)
    
    # Simple rhythm game simulation
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 40px; background: rgba(0, 245, 255, 0.1); border-radius: 20px;">
            <div style="width: 100px; height: 100px; background: linear-gradient(135deg, #00f5ff, #7b2cbf); 
                        border-radius: 50%; margin: 20px auto; animation: pulse 1s infinite;">
            </div>
            <p style="color: #00f5ff; font-size: 1.5rem;">🎵 Click when the circle pulses! 🎵</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🎯 TAP!", key="tap_button", use_container_width=True):
            score += random.randint(5, 15)
            st.session_state.vibe_score = score
            st.success(f"Nice timing! +{random.randint(5, 15)} points!")
        
        st.metric("Current Score", score)
        
        if score >= 50:
            st.balloons()
            st.success("🎉 You're in the ZONE! Stress level decreasing...")
            st.session_state.stress_level = max(0, st.session_state.stress_level - 5)

def play_meme_therapy():
    st.markdown("### 💬 Meme Therapy")
    st.markdown("Turn your stress into humor! Describe your problem and we'll meme-ify it.")
    
    problem = st.text_input("What's stressing you out?", placeholder="e.g., My code has 99 bugs...")
    
    if problem:
        meme_templates = [
            f"*Me dealing with '{problem}'* 🙃 vs *How I think I'm handling it* 😎",
            f"Nobody: ... \nAbsolutely no one: ... \nMe at 3 AM thinking about '{problem}': 👁️👄👁️",
            f"'{problem}' entering my life 🚪🏃‍♂️ My peace: 🏃‍♂️💨",
            f"POV: You just remembered '{problem}' exists 😩",
            f"Current mood: '{problem}' but make it ✨aesthetic✨"
        ]
        
        st.markdown(f"""
        <div style="background: rgba(123, 44, 191, 0.2); padding: 30px; border-radius: 15px; text-align: center;">
            <h3 style="color: #ff006e;">Your Stress Meme 🎭</h3>
            <p style="font-size: 1.3rem; color: #fff;">{random.choice(meme_templates)}</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Generate Another Meme 🔄"):
            st.rerun()
        
        st.info("😂 Laughter releases endorphins! Your stress level just dropped a bit.")
        st.session_state.stress_level = max(0, st.session_state.stress_level - 3)

def play_focus_flow():
    st.markdown("### 🎯 Focus Flow - Pomodoro Gaming")
    
    task = st.text_input("What task are you focusing on?", placeholder="Study for exam...")
    
    if task:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div style="background: rgba(255, 190, 11, 0.2); padding: 20px; border-radius: 15px; text-align: center;">
                <h2 style="color: #ffbe0b;">25:00</h2>
                <p>Focus Time</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🚀 Start Focus Session"):
                st.session_state.focus_active = True
                st.info("Focus mode activated! Complete this session to earn XP!")
        
        with col2:
            xp = st.session_state.get('focus_xp', 0)
            level = xp // 100 + 1
            st.markdown(f"""
            <div style="background: rgba(0, 255, 136, 0.2); padding: 20px; border-radius: 15px; text-align: center;">
                <h2 style="color: #00ff88;">Level {level}</h2>
                <p>{xp} XP earned</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("✅ Complete Task (+25 XP)"):
                st.session_state.focus_xp = xp + 25
                st.success("Task completed! +25 XP earned!")
                st.balloons()

def play_self_care_game():
    st.markdown("### 💅 Self-Care Sunday Simulator")
    
    routine_steps = [
        ("🧴 Cleanser", "Start with a gentle cleanser. Breathe deeply..."),
        ("💧 Toner", "Apply toner while saying one thing you love about yourself..."),
        ("✨ Serum", "Vitamin C for your skin, positive thoughts for your soul..."),
        ("💆 Face Mask", "10 minutes of peace. You deserve this..."),
        ("🧴 Moisturizer", "Seal in the goodness. You are radiant...")
    ]
    
    current_step = st.session_state.get('skincare_step', 0)
    
    if current_step < len(routine_steps):
        step_name, instruction = routine_steps[current_step]
        st.markdown(f"""
        <div style="background: rgba(255, 105, 180, 0.2); padding: 30px; border-radius: 20px; text-align: center;">
            <h2 style="color: #ff69b4;">{step_name}</h2>
            <p style="font-size: 1.2rem; color: #fff;">{instruction}</p>
        </div>
        """, unsafe_allow_html=True)
        
        affirmation = st.text_input("Say something kind to yourself:", placeholder="I am worthy of love and care...")
        
        if st.button("Complete Step ✨") and affirmation:
            st.session_state.skincare_step = current_step + 1
            st.success(f"Beautiful! Remember: {affirmation} 💕")
            st.session_state.stress_level = max(0, st.session_state.stress_level - 4)
            st.rerun()
    else:
        st.balloons()
        st.success("🎉 Self-Care Routine Complete! You're glowing inside and out!")
        st.session_state.skincare_step = 0

def play_mood_garden():
    st.markdown("### 🌸 Mood Garden")
    
    mood = st.select_slider(
        "How are you feeling?",
        options=["😢 Sad", "😐 Meh", "🙂 Okay", "😊 Good", "🌟 Amazing"],
        value="🙂 Okay"
    )
    
    flowers = {
        "😢 Sad": ("🥀", "A wilting flower - but with care, it will bloom again"),
        "😐 Meh": ("🌱", "A seedling - growth is happening, even if you can't see it"),
        "🙂 Okay": ("🌷", "A tulip - steady and resilient"),
        "😊 Good": ("🌻", "A sunflower - reaching for the light"),
        "🌟 Amazing": ("🌸", "Cherry blossoms - in full, beautiful bloom")
    }
    
    flower, message = flowers[mood]
    
    garden = st.session_state.get('garden_flowers', [])
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style="background: rgba(144, 238, 144, 0.2); padding: 30px; border-radius: 15px; text-align: center;">
            <p style="font-size: 4rem;">{flower}</p>
            <p style="color: #90ee90;">{message}</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Plant in Garden 🌱"):
            garden.append(flower)
            st.session_state.garden_flowers = garden[-20:]  # Keep last 20
            st.success("Planted! Watch your garden grow 🌿")
    
    with col2:
        st.markdown("**Your Garden:**")
        if garden:
            garden_display = " ".join(garden)
            st.markdown(f"""
            <div style="background: rgba(0, 100, 0, 0.2); padding: 20px; border-radius: 15px; font-size: 2rem;">
                {garden_display}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.info("Plant your first flower to start your garden!")

def play_boundary_game():
    st.markdown("### 💜 Boundary Builder")
    
    scenarios = [
        {
            "situation": "Your friend asks to borrow money for the third time this month.",
            "responses": [
                ("I'd love to help but I can't right now.", 3),
                ("Sure, here you go!", 0),
                ("I've noticed this happening often. Let's talk about it.", 5),
            ]
        },
        {
            "situation": "Your boss asks you to work late AGAIN, without overtime pay.",
            "responses": [
                ("I'll check my schedule and get back to you.", 3),
                ("Okay, I'll stay.", 0),
                ("I have commitments after work hours. Let's discuss priorities.", 5),
            ]
        },
        {
            "situation": "A family member criticizes your life choices at dinner.",
            "responses": [
                ("I appreciate your concern, but I'm happy with my choices.", 5),
                ("You're right, I should change.", 0),
                ("Can we talk about something else?", 3),
            ]
        }
    ]
    
    scenario = random.choice(scenarios)
    boundary_score = st.session_state.get('boundary_score', 0)
    
    st.markdown(f"""
    <div style="background: rgba(138, 43, 226, 0.2); padding: 25px; border-radius: 15px;">
        <h4 style="color: #8a2be2;">Scenario:</h4>
        <p style="font-size: 1.2rem; color: #fff;">{scenario['situation']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("**How do you respond?**")
    
    for i, (response, points) in enumerate(scenario['responses']):
        if st.button(response, key=f"boundary_{i}"):
            st.session_state.boundary_score = boundary_score + points
            if points == 5:
                st.success("🎉 Excellent boundary! You're protecting your peace.")
            elif points == 3:
                st.info("Good start! You're learning to set boundaries.")
            else:
                st.warning("That's okay! Boundaries take practice. Try again!")
            st.session_state.stress_level = max(0, st.session_state.stress_level - points)
    
    st.metric("Boundary Strength", f"{boundary_score} pts")

def play_mind_puzzles():
    st.markdown("### 🧩 Mind Sharp Puzzles")
    
    puzzle_type = st.radio("Choose your puzzle:", ["Sudoku Light", "Word Association", "Pattern Recognition"])
    
    if puzzle_type == "Sudoku Light":
        st.markdown("Fill in the missing number (1-4):")
        grid = [
            [1, 2, "?", 4],
            [3, 4, 1, 2],
            [2, 1, 4, 3],
            [4, 3, 2, 1]
        ]
        
        cols = st.columns(4)
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                with cols[j]:
                    if cell == "?":
                        answer = st.number_input("", min_value=1, max_value=4, key=f"sudoku_{i}_{j}")
                    else:
                        st.markdown(f"<div style='text-align:center; font-size:1.5rem; padding:10px;'>{cell}</div>", unsafe_allow_html=True)
        
        if st.button("Check Answer"):
            if answer == 3:
                st.success("🎉 Correct! Your mind is sharp!")
                st.session_state.stress_level = max(0, st.session_state.stress_level - 5)
            else:
                st.error("Try again! The answer follows Sudoku rules.")
    
    elif puzzle_type == "Word Association":
        words = ["Peace", "Calm", "Serenity", "Tranquil"]
        target = random.choice(words)
        
        st.markdown(f"**Find a word associated with: {target}**")
        association = st.text_input("Your word:", placeholder="Type a related word...")
        
        positive_words = ["quiet", "relaxed", "peaceful", "still", "gentle", "soft", "rest", "zen", "harmony", "balance"]
        
        if association:
            if association.lower() in positive_words or len(association) > 3:
                st.success("Great association! Your mind is making peaceful connections.")
                st.session_state.stress_level = max(0, st.session_state.stress_level - 3)
    
    elif puzzle_type == "Pattern Recognition":
        st.markdown("**What comes next?** 🔵 🔴 🔵 🔵 🔴 🔵 🔵 🔵 ?")
        options = ["🔴", "🔵", "🟢"]
        answer = st.radio("Select:", options)
        
        if st.button("Submit"):
            if answer == "🔴":
                st.success("🎉 Correct! The pattern adds one 🔵 before each 🔴")
                st.session_state.stress_level = max(0, st.session_state.stress_level - 5)
            else:
                st.info("Look at how many 🔵 appear before each 🔴!")

def play_memory_game():
    st.markdown("### 📚 Memory Lane")
    
    # Memory card game
    if 'memory_cards' not in st.session_state:
        cards = ['🌅', '🌈', '🌸', '🎵', '☀️', '🌙'] * 2
        random.shuffle(cards)
        st.session_state.memory_cards = cards
        st.session_state.revealed = [False] * 12
        st.session_state.matched = []
        st.session_state.first_pick = None
    
    st.markdown("Match the pairs! Click cards to reveal.")
    
    cols = st.columns(4)
    for i, card in enumerate(st.session_state.memory_cards):
        col_idx = i % 4
        with cols[col_idx]:
            if i in st.session_state.matched:
                st.markdown(f"<div style='font-size:2rem; text-align:center; padding:20px; opacity:0.5;'>{card}</div>", unsafe_allow_html=True)
            elif st.session_state.revealed[i]:
                st.markdown(f"<div style='font-size:2rem; text-align:center; padding:20px;'>{card}</div>", unsafe_allow_html=True)
            else:
                if st.button("❓", key=f"mem_{i}"):
                    if st.session_state.first_pick is None:
                        st.session_state.first_pick = i
                        st.session_state.revealed[i] = True
                    else:
                        first = st.session_state.first_pick
                        if st.session_state.memory_cards[first] == st.session_state.memory_cards[i]:
                            st.session_state.matched.extend([first, i])
                            st.success("Match found! 🎉")
                            st.session_state.stress_level = max(0, st.session_state.stress_level - 2)
                        st.session_state.revealed[i] = True
                        st.session_state.first_pick = None
                    st.rerun()
    
    if len(st.session_state.matched) == 12:
        st.balloons()
        st.success("🎉 All matched! Your memory is excellent!")
        if st.button("Play Again"):
            del st.session_state.memory_cards
            st.rerun()

def play_mindful_moments():
    st.markdown("### ☕ Mindful Moments")
    
    exercise = st.selectbox(
        "Choose your mindful exercise:",
        ["Deep Breathing", "Body Scan", "Gratitude Practice", "5-4-3-2-1 Grounding"]
    )
    
    if exercise == "Deep Breathing":
        st.markdown("""
        <div style="background: rgba(205, 133, 63, 0.2); padding: 30px; border-radius: 20px; text-align: center;">
            <h3 style="color: #cd853f;">4-7-8 Breathing Technique</h3>
            <p style="font-size: 1.2rem;">Follow along with the animation...</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Start Breathing Exercise 🌬️"):
            placeholder = st.empty()
            for cycle in range(3):
                for i in range(4):
                    placeholder.markdown(f"### 🫁 INHALE... {4-i}")
                    time.sleep(1)
                for i in range(7):
                    placeholder.markdown(f"### ⏸️ HOLD... {7-i}")
                    time.sleep(1)
                for i in range(8):
                    placeholder.markdown(f"### 💨 EXHALE... {8-i}")
                    time.sleep(1)
            placeholder.markdown("### ✨ Well done! Feel the calm wash over you.")
            st.session_state.stress_level = max(0, st.session_state.stress_level - 10)
    
    elif exercise == "5-4-3-2-1 Grounding":
        st.markdown("**Ground yourself in the present moment:**")
        
        st.text_input("👁️ 5 things you can SEE:", placeholder="desk, window, plant, cup, book...")
        st.text_input("✋ 4 things you can TOUCH:", placeholder="keyboard, fabric, table, warmth...")
        st.text_input("👂 3 things you can HEAR:", placeholder="birds, typing, breathing...")
        st.text_input("👃 2 things you can SMELL:", placeholder="coffee, fresh air...")
        st.text_input("👅 1 thing you can TASTE:", placeholder="mint, water...")
        
        if st.button("Complete Grounding ✨"):
            st.success("You are here. You are present. You are safe. 🌿")
            st.session_state.stress_level = max(0, st.session_state.stress_level - 8)
    
    elif exercise == "Gratitude Practice":
        st.markdown("**List 3 things you're grateful for today:**")
        g1 = st.text_input("1.", placeholder="I'm grateful for...")
        g2 = st.text_input("2.", placeholder="I'm grateful for...")
        g3 = st.text_input("3.", placeholder="I'm grateful for...")
        
        if st.button("Save Gratitude 💕"):
            if g1 and g2 and g3:
                st.success("Gratitude recorded! Focusing on positives reduces stress by 25%")
                st.session_state.stress_level = max(0, st.session_state.stress_level - 7)

# Emergency Response System
def emergency_response(stress_level, user_profile):
    if stress_level > 80:
        st.markdown("""
        <div class="stress-level-critical">
            <h2>🚨 CRITICAL ALERT - ARC WESTA EMERGENCY PROTOCOL ACTIVATED 🚨</h2>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 📞 Auto-Dial Initiated:
            - **Emergency Services**: 911
            - **Mental Health Helpline**: 988
            - **Crisis Text Line**: Text HOME to 741741
            """)
            
            st.error("⚠️ If you're in immediate danger, please call 911 directly.")
        
        with col2:
            st.markdown("""
            ### 📱 SMS Alert Sent To:
            - Emergency Contact 1
            - Emergency Contact 2
            - Primary Care Physician
            """)
            
            st.warning("📍 Location shared with emergency contacts")
        
        # Simulated emergency actions
        st.markdown("""
        <div style="background: rgba(255, 0, 0, 0.2); padding: 20px; border-radius: 15px; border: 2px solid red;">
            <h3 style="color: #ff4444;">🤖 ARC WESTA Action Log:</h3>
            <ul style="color: #ffcccc;">
                <li>✅ Stress level critical - Emergency protocol initiated</li>
                <li>✅ Analyzing breathing patterns...</li>
                <li>✅ Sending automated SMS to emergency contacts...</li>
                <li>✅ Preparing ambulance dispatch request...</li>
                <li>✅ Logging incident for medical records...</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### 💚 Immediate Calming Protocol:")
        st.markdown("""
        **ARC WESTA is with you. Take a deep breath with me:**
        
        🫁 **INHALE** slowly... 2... 3... 4...
        
        ⏸️ **HOLD** gently... 2... 3... 4... 5... 6... 7...
        
        💨 **EXHALE** completely... 2... 3... 4... 5... 6... 7... 8...
        
        **You are not alone. Help is on the way.**
        """)

# Main Dashboard
def main_dashboard():
    # Header with live indicator
    col1, col2, col3 = st.columns([2, 3, 2])
    
    with col1:
        st.markdown("""
        <div class="live-indicator">
            <div class="live-dot"></div>
            <span style="color: #ff4444; font-family: 'Orbitron', monospace; font-weight: bold;">LIVE MONITORING</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown('<h1 class="main-title">ARC WESTA</h1>', unsafe_allow_html=True)
    
    with col3:
        current_time = datetime.now().strftime("%H:%M:%S")
        st.markdown(f"""
        <div style="text-align: right; font-family: 'Orbitron', monospace; color: #00f5ff;">
            <p style="font-size: 1.5rem;">{current_time}</p>
            <p style="color: #7b2cbf;">Neural Link Active</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Neural wave animation
    st.markdown('<div class="neural-wave"></div>', unsafe_allow_html=True)
    
    # Sidebar for user profile and settings
    with st.sidebar:
        st.markdown("## 👤 User Profile")
        
        name = st.text_input("Name", placeholder="Enter your name")
        age = st.number_input("Age", min_value=10, max_value=100, value=25)
        gender = st.selectbox("Gender", ["Male", "Female", "Non-binary", "Prefer not to say"])
        
        st.markdown("---")
        st.markdown("## 📱 Emergency Contacts")
        
        contact1 = st.text_input("Emergency Contact 1", placeholder="Phone number")
        contact2 = st.text_input("Emergency Contact 2", placeholder="Phone number")
        doctor = st.text_input("Doctor's Number", placeholder="Phone number")
        
        st.markdown("---")
        st.markdown("## ⚙️ Monitoring Settings")
        
        sensitivity = st.slider("Detection Sensitivity", 1, 10, 5)
        auto_call = st.checkbox("Enable Auto-Emergency Call", value=True)
        auto_sms = st.checkbox("Enable Auto-SMS Alerts", value=True)
        
        st.session_state.user_profile = {
            'name': name,
            'age': age,
            'gender': gender,
            'contacts': [contact1, contact2, doctor],
            'sensitivity': sensitivity,
            'auto_call': auto_call,
            'auto_sms': auto_sms
        }
    
    # Main content area
    main_col1, main_col2 = st.columns([2, 1])
    
    with main_col1:
        st.markdown("### 📊 Real-Time Stress Analysis")
        
        # Stress level slider for simulation
        stress_input = st.slider(
            "Current Stress Level (simulated electron flow reading)",
            0, 100, st.session_state.stress_level,
            help="In real deployment, this would be measured via biosensors"
        )
        st.session_state.stress_level = stress_input
        
        # Get stress classification
        stress_info = get_stress_classification(stress_input)
        
        # Display stress level card
        st.markdown(f"""
        <div class="{stress_info['class']}">
            <h2>{stress_info['emoji']} {stress_info['name']}</h2>
            <p><strong>Description:</strong> {stress_info['description']}</p>
            <p><strong>Recommended Action:</strong> {stress_info['action']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Example scenarios
        with st.expander("📋 Example scenarios for this level"):
            for example in stress_info['examples']:
                st.markdown(f"- {example}")
        
        # Trigger emergency response if critical
        if stress_input > 80:
            emergency_response(stress_input, st.session_state.user_profile)
    
    with main_col2:
        st.markdown("### 🔬 Biometric Data")
        
        # Simulated electron flow display
        st.markdown("""
        <div class="electron-display">
            <div style="text-align: center;">
                <p style="font-size: 2rem; color: #00f5ff; font-family: 'Orbitron', monospace;">⚡</p>
                <p style="color: #fff; font-family: 'Rajdhani', sans-serif;">Electron Flow</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Metrics
        electron_flow = random.uniform(0.5, 2.5) * (1 + stress_input/100)
        cortisol_est = 10 + (stress_input * 0.5)
        heart_rate_var = 60 - (stress_input * 0.3)
        
        st.metric("Electron Flow", f"{electron_flow:.2f} μA", f"{'+' if stress_input > 50 else ''}{(electron_flow - 1.5):.2f}")
        st.metric("Est. Cortisol", f"{cortisol_est:.1f} μg/dL", f"{'+' if stress_input > 50 else ''}{(cortisol_est - 20):.1f}")
        st.metric("HRV Index", f"{heart_rate_var:.1f}", f"{(heart_rate_var - 45):.1f}")
    
    st.markdown("---")
    
    # Game sections based on age
    st.markdown("## 🎮 Therapeutic Gaming Zone")
    
    age = st.session_state.user_profile.get('age', 25)
    gender = st.session_state.user_profile.get('gender', 'Prefer not to say')
    
    game_tabs = st.tabs(["🎮 Gen Z Games", "👑 Women's Corner", "🎯 Wisdom Zone", "🌟 All Games"])
    
    with game_tabs[0]:
        gen_z_games()
    
    with game_tabs[1]:
        gen_z_women_games()
    
    with game_tabs[2]:
        mature_games()
    
    with game_tabs[3]:
        st.markdown("### 🌟 Complete Game Library")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Quick Relief Games:**")
            st.markdown("""
            - 🫧 Bubble Pop Therapy
            - 🎨 Color by Emotions
            - 🌊 Ocean Wave Meditation
            - 🔔 Sound Bowl Healing
            """)
        
        with col2:
            st.markdown("**Social Games:**")
            st.markdown("""
            - 💬 Anonymous Support Chat
            - 🤝 Empathy Challenge
            - 📝 Group Journaling
            - 🎭 Emotion Charades
            """)
        
        with col3:
            st.markdown("**Physical Games:**")
            st.markdown("""
            - 🧘 Yoga Poses
            - 💃 Dance Therapy
            - 🚶 Walking Meditation
            - 🤸 Stretch & Breathe
            """)
    
    st.markdown("---")
    
    # Stress Level Guide
    with st.expander("📖 Understanding Stress Levels - Complete Guide"):
        st.markdown("""
        ### ARC WESTA Stress Classification System
        
        Our AI uses advanced electron flow measurement and stress wave detection to classify mental stress into five distinct levels:
        """)
        
        levels_col1, levels_col2 = st.columns(2)
        
        with levels_col1:
            st.markdown("""
            <div class="stress-level-soft" style="margin: 10px 0;">
                <h4>😌 SOFT STRESS (0-20%)</h4>
                <p>Minor everyday concerns that don't significantly impact daily functioning.</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Child not eating vegetables</li>
                    <li>Minor work task pending</li>
                    <li>Running slightly late</li>
                </ul>
                <p><strong>Action:</strong> Light games, no intervention needed</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="stress-level-beginner" style="margin: 10px 0;">
                <h4>😐 BEGINNER STRESS (21-40%)</h4>
                <p>Noticeable stress requiring attention but still manageable.</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Important presentation tomorrow</li>
                    <li>Financial planning concerns</li>
                    <li>Social event anxiety</li>
                </ul>
                <p><strong>Action:</strong> Therapeutic games, breathing exercises</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="stress-level-moderate" style="margin: 10px 0;">
                <h4>😟 MODERATE STRESS (41-60%)</h4>
                <p>Significant stress affecting daily function.</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Job interview anxiety</li>
                    <li>Health test results waiting</li>
                    <li>Major life decisions</li>
                </ul>
                <p><strong>Action:</strong> Intensive calming, consider support contact</p>
            </div>
            """, unsafe_allow_html=True)
        
        with levels_col2:
            st.markdown("""
            <div class="stress-level-high" style="margin: 10px 0;">
                <h4>😰 ADVANCED/HIGH STRESS (61-80%)</h4>
                <p>Severe stress levels requiring professional support.</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Loss of loved one</li>
                    <li>Severe financial crisis</li>
                    <li>Relationship breakdown</li>
                </ul>
                <p><strong>Action:</strong> Alert mode, preparing emergency contacts</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="stress-level-critical" style="margin: 10px 0;">
                <h4>🆘 CRITICAL/EMERGENCY (81-100%)</h4>
                <p>CRITICAL - Immediate intervention required.</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Panic attack</li>
                    <li>Suicidal thoughts</li>
                    <li>Severe mental breakdown</li>
                </ul>
                <p><strong>Action:</strong> AUTO-DIAL emergency services, ambulance dispatch</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 30px; background: rgba(0, 245, 255, 0.05); border-radius: 20px;">
        <p style="font-family: 'Orbitron', monospace; color: #00f5ff; font-size: 1.2rem;">
            🤖 ARC WESTA - Adaptive Responsive Companion for Wellness, Emergency Support, Therapeutic Assistance
        </p>
        <p style="color: #7b2cbf;">
            Running 24/7 | Neural Link v3.0 | Electron Flow Detection Active
        </p>
        <p style="color: #555; font-size: 0.9rem;">
            ⚠️ This is a prototype demonstration. In a real emergency, please call your local emergency services directly.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Main app flow
if not st.session_state.intro_complete:
    show_intro()
else:
    main_dashboard()
