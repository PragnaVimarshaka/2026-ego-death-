import streamlit as st
import os

# 1. Page Configuration
st.set_page_config(page_title="2026: Ego Death Simulation", page_icon="👁️", layout="centered")

# 2. Aesthetic Styles
st.markdown("""
    <style>
    .stApp { background-color: #050505; color: #d1d1d1; font-family: 'Courier New', Courier, monospace; }
    .stButton>button { 
        width: 100%; border-radius: 2px; background-color: #1a1a1a; 
        color: #00ffcc; border: 1px solid #00ffcc; 
        padding: 15px; font-size: 18px; transition: 0.4s;
        text-transform: uppercase; letter-spacing: 2px;
    }
    .stButton>button:hover { 
        background-color: #00ffcc; color: black; 
        box-shadow: 0 0 20px #00ffcc;
    }
    h1, h2, h3 { color: #00ffcc; text-align: center; text-transform: uppercase; letter-spacing: 3px; }
    .diagnostic-box { 
        background-color: #111; padding: 25px; border-radius: 5px; 
        border-left: 5px solid #00ffcc; border-right: 5px solid #00ffcc;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Session State
if 'step' not in st.session_state:
    st.session_state.step = 0
    st.session_state.choices = {}

# ------------------------------------------------------------------
# 4. APP LOGIC (Fixed for 2026 Updates)
# ------------------------------------------------------------------

# STEP 0: THE PROLOGUE
if st.session_state.step == 0:
    st.title("2026: THE EGO DEATH")
    if os.path.exists("Audio/1.wav"): st.audio("Audio/1.wav", format="audio/wav", autoplay=True)
    if os.path.exists("Img/1.jpg"): 
        # FIX: width='stretch' භාවිතා කර ඇත
        st.image("Img/1.jpg", width='stretch')
    
    st.markdown("""
    ### PREPARE YOURSELF.
    The year 2026 is not a destination. It is a psychological precipice where the 'I' you have built begins to dissolve. 
    Your career, your social status, and the masks you wear are about to vanish.
    """)
    if st.button("ENTER THE VOID"):
        st.session_state.step = 1
        st.rerun()

# STEP 1: THE GATEWAY
elif st.session_state.step == 1:
    st.subheader("STEP 1: THE GATEWAY OF IDENTITY")
    if os.path.exists("Audio/2.wav"): st.audio("Audio/2.wav", format="audio/wav", autoplay=True)
    if os.path.exists("Img/1.jpg"): 
        # FIX: width='stretch' භාවිතා කර ඇත
        st.image("Img/1.jpg", width='stretch')
    
    st.write("2026 arrives with a haunting silence. Your digital footprint and career titles are gone. You stand in a vast, gray void. How does your system react?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("A) Search for a task to regain control"):
            st.session_state.choices['Step1'] = 'A'
            st.session_state.step = 2
            st.rerun()
    with col2:
        if st.button("B) Wait for an authority to guide you"):
            st.session_state.choices['Step1'] = 'B'
            st.session_state.step = 2
            st.rerun()

# STEP 2 & 3: CONFRONTATION & DISSOLUTION
elif st.session_state.step == 2:
    st.subheader("STEP 2 & 3: THE SHADOW & THE SACRIFICE")
    if os.path.exists("Audio/3.wav"): st.audio("Audio/3.wav", format="audio/wav", autoplay=True)
    if os.path.exists("Img/2.jpg"): 
        # FIX: width='stretch' භාවිතා කර ඇත
        st.image("Img/2.jpg", width='stretch')
    
    st.write("A younger version of you emerges from the fog, clutching a rusted box that hums with old tears. The sky above is fracturing. To pass into 2027, you must make a choice.")
    
    # Choice for Child
    st.markdown("---")
    st.write("**How do you interact with the Child?**")
    choice_child = st.radio("Select your reaction:", ["Take the box away to protect them (C)", "Sit on the ground and listen to them (D)"], label_visibility="collapsed")
    
    # Choice for Sacrifice
    st.markdown("---")
    st.write("**What will you sacrifice to the void?**")
    choice_sac = st.radio("Select your sacrifice:", ["My need to be right (E)", "My need to be liked (F)"], label_visibility="collapsed")
    
    if st.button("COMPLETE DIAGNOSTIC"):
        st.session_state.choices['Step2'] = 'C' if "(C)" in choice_child else 'D'
        st.session_state.choices['Step3'] = 'E' if "(E)" in choice_sac else 'F'
        st.session_state.step = 4
        st.rerun()

# STEP 4: THE REVELATION
elif st.session_state.step == 4:
    st.title("DIAGNOSTIC COMPLETE")
    if os.path.exists("Audio/4.wav"): st.audio("Audio/4.wav", format="audio/wav", autoplay=True)
    
    res = st.session_state.choices
    
    st.markdown("<div class='diagnostic-box'>", unsafe_allow_html=True)
    
    # Logic for Insights
    if res.get('Step1') == 'A':
        st.error("**THE MANAGER:** You use productivity to suppress worthlessness. In 2026, you must learn the art of 'Being' without 'Doing'.")
    else:
        st.warning("**THE COMPLIANT:** You have outsourced your existence to others. Reclaiming self-leadership is your only survival.")
        
    if res.get('Step2') == 'D':
        st.success("**SELF-ENERGY:** You possess Curiosity and Compassion. This is your greatest asset for the 2026 transition.")
    else:
        st.warning("**THE FIREFIGHTER:** You are suppressing pain rather than healing it. The box will only get heavier.")
        
    if res.get('Step3') == 'E':
        st.info("**THE INTELLECTUALIZER:** Logic is your shield against vulnerability. Letting it go is the only way to find wisdom.")
    else:
        st.info("**THE PEOPLE PLEASER:** You live as a mirror to others. In 2026, the mirrors will break. It is time to see yourself.")
        
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    st.write("To receive your full **Shadow Integration Report** and the **2026 Survival Toolkit (PDF)**, click below.")
    st.link_button("GET FULL REPORT ($5)", "https://buymeacoffee.com/PragnaVimarshaka/e/494018")
    
    if st.button("RE-ENTER THE VOID"):
        st.session_state.step = 0
        st.session_state.choices = {}
        st.rerun()