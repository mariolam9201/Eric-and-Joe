import streamlit as st
import time

# Page configuration
st.set_page_config(
    page_title="Joe and Eric's Big Celebration! 🎉",
    page_icon="🌈",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for rainbow styling and big text
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #fef6e4 0%, #ffeedd 100%);
    }
    .big-banner {
        font-family: 'Comic Sans MS', 'Chalkboard SE', sans-serif;
        font-size: 4.5rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(45deg, #FF007F, #FF5E00, #FFAE00, #00B259, #0088FF, #7B00FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 2px 2px 10px rgba(0,0,0,0.15);
        margin-top: 0px;
        margin-bottom: 5px;
        line-height: 1.2;
    }
    .subtitle {
        font-size: 1.8rem;
        text-align: center;
        color: #ff4b4b;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# 🌟 BIG WORDS AT THE TOP
st.markdown('<h1 class="big-banner">JOE AND ERIC IS GAY! 🏳️‍🌈</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">🎉 The Ultimate Party Edition 🎉</p>', unsafe_allow_html=True)

# Funny Interactive Party Buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🎉 Blast Confetti!", use_container_width=True):
        st.balloons()
        st.toast("CONFETA BLASTED! 🥳")

with col2:
    if st.button("🎺 Blow Horn!", use_container_width=True):
        st.toast("TOOT TOOT! Joe & Eric are partying! 📯", icon="🎺")
        st.balloons()

with col3:
    if st.button("🌈 Rainbow Blast!", use_container_width=True):
        st.snow()  # snow-like flurry of joy!
        st.toast("Double Rainbow Activated! 🌈✨")

# Display the Funny Picture
st.markdown("### 📸 The Official Celebration Photo")

# Direct link to the image
image_url = "https://raw.githubusercontent.com/username/joe-and-eric-gay-party/main/party_picture.jpg"

# Fallback mechanism / display image
try:
    st.image("party_picture.jpg", caption="Joe & Eric having the time of their lives! 🕺🕺", use_container_width=True)
except Exception:
    # If run locally without file yet, show placeholder or image URL
    st.image("https://i.imgur.com/your-hosted-image-url.jpg", caption="Joe & Eric Party!", use_container_width=True)

# Funny Quote / Interactive Meter
st.markdown("---")
st.subheader("🔥 Party Metrics")

happiness_level = st.slider("How hyped are Joe and Eric right now?", 0, 100, 100)
if happiness_level > 80:
    st.success(f"🚀 Maximum Joy Detected: {happiness_level}%! Time to dance!")
elif happiness_level > 50:
    st.info(f"✨ Solid Vibes: {happiness_level}%!")
else:
    st.warning("⚠️ Warning: Needs more confetti!")

# Fun message generator
st.markdown("### 💌 Send Joe & Eric a Party Message")
guest_name = st.text_input("Your Name:", placeholder="e.g. Best Friend")
message_type = st.selectbox(
    "Choose a vibe:",
    ["Congrats, you legends! 🥂", "I'm crashing the wedding/party! 🎂", "Keep being awesome! 💖", "Who bought the cake? 🍰"]
)

if st.button("Post to Party Wall 📝"):
    if guest_name:
        st.success(f"💌 **{guest_name}** says: *\"{message_type}\"* 🎉")
    else:
        st.error("Enter your name first!")

st.markdown("""
<div style='text-align: center; color: gray; margin-top: 50px; font-size: 0.8rem;'>
    Made with ❤️ and Streamlit | Live and Proud 🌈
</div>
""", unsafe_allow_html=True)
