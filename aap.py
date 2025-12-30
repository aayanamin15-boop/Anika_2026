import streamlit as st
import time
from datetime import datetime

# --- Page Configuration ---
st.set_page_config(page_title="Anika's 2026 Surprise", page_icon="🏔️", layout="centered")

# --- Custom Styling ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0.5)), 
                    url("https://images.unsplash.com/photo-1483921020237-2ff51e8e4b22?q=80&w=2070&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .main-box {
        background-color: rgba(255, 255, 255, 0.94);
        padding: 35px;
        border-radius: 30px;
        border: 2px solid #AED6F1;
        box-shadow: 0 15px 35px rgba(0,0,0,0.3);
        text-align: center;
    }
    .headline { 
        color: #1B4F72; 
        font-family: 'Georgia', serif;
        font-weight: bold;
        font-size: 38px;
        margin-bottom: 20px;
    }
    .poem-text {
        font-family: 'Times New Roman', serif;
        font-size: 21px;
        line-height: 1.7;
        color: #2C3E50;
        font-style: italic;
        white-space: pre-wrap;
    }
    .stButton>button { 
        border-radius: 30px; 
        background: linear-gradient(45deg, #1B4F72, #4A90E2);
        color: white; 
        font-size: 18px;
        font-weight: bold;
        padding: 10px 30px;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(74, 144, 226, 0.4);
    }
    </style>
    """, unsafe_allow_html=True)

# --- State Management ---
if 'page' not in st.session_state:
    st.session_state.page = "welcome"
if 'score' not in st.session_state:
    st.session_state.score = 0

# --- Page 1: Welcome ---
if st.session_state.page == "welcome":
    st.snow()
    st.markdown("<div class='main-box'>", unsafe_allow_html=True)
    st.markdown("<h1 class='headline'>🎭 Welcome to Your Theater, Anika</h1>", unsafe_allow_html=True)
    st.image("https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExOHR6dnB4bmR4eGdzOHR4eGdzOHR4eGdzOHR4eGdzOHR4eGdzOHR4JmVwPXYxX2ludGVybmFsX2dpZl9ieV9pZCZjdD1n/MLhTE2u44A4F6/giphy.gif")
    st.write("### The show is about to begin...")
    if st.button("Enter the Show ✨"):
        st.session_state.page = "poem"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Page 2: Poem ---
elif st.session_state.page == "poem":
    st.markdown("<div class='main-box'>", unsafe_allow_html=True)
    st.markdown("<h1 class='headline'>✨ 𝓕𝓸𝓻 𝓜𝓲𝓷𝓮 𝓐𝓷𝓲𝓴𝓪 ✨</h1>", unsafe_allow_html=True)
    poem_1 = """
Tumhari muskaan mein
Meri har thakaan utar jaati hai,
Tum saamne ho na ho,
Dil ko bas tumhari aadat ho jaati hai.

Main ishq ka daawa nahi karta,
Bas itna sa maanta hoon,
Tum meri zindagi ka
Sabse khoobsurat khayaal ho.

Kuch baatein alfaazon ki
Mohtaaj nahi hoti,
Tum meri aankhon mein bas jao,
Yahi mohabbat hoti.

Agar kabhi poochho
Mujhe kya chahiye zindagi se,
Toh ek tum, aur thoda sa sukoon
Bas itni si khwahish hoti.
    """
    st.markdown(f"<p class='poem-text'>{poem_1}</p>", unsafe_allow_html=True)
    if st.button("See Our 2025 Memories 📸"):
        st.session_state.page = "memories"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Page 3: 2025 Memories ---
elif st.session_state.page == "memories":
    st.markdown("<div class='main-box'>", unsafe_allow_html=True)
    st.markdown("<h1 class='headline'>📸 Our 2025 Memories</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.image("1000033709.jpg", caption="Your beautiful smile ❤️")
        st.image("1000033710.jpg", caption="Our orange friend 🐾")
        st.image("1000033707.jpg", caption="Always in my thoughts...")
    with col2:
        st.image("1000033706.jpg", caption="My favorite person 🌟")
        st.image("1000033711.jpg", caption="Little moments of love 🐈")
    
    st.divider()
    if st.button("The Final Challenge →"):
        st.session_state.page = "game"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Page 4: Love Game ---
elif st.session_state.page == "game":
    st.markdown("<div class='main-box'>", unsafe_allow_html=True)
    st.markdown("<h1 class='headline'>❄️ The Love Challenge ❄️</h1>", unsafe_allow_html=True)
    st.write("#### Send 5 Hearts to melt the winter ice!")
    st.title(f"{'❤️' * st.session_state.score}")
    if st.button("Tap to Send Love ❤️"):
        st.session_state.score += 1
        st.toast("Heart added!")
        st.rerun()
    if st.session_state.score >= 5:
        st.balloons()
        if st.button("CLICK FOR THE BIGGEST SURPRISE 🎁"):
            st.session_state.page = "surprise"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Page 5: New Year 2026 Surprise ---
elif st.session_state.page == "surprise":
    st.snow()
    st.markdown("<div class='main-box'>", unsafe_allow_html=True)
    st.markdown("<h1 class='headline'>Happy New Year 2026, Anika! 🥂</h1>", unsafe_allow_html=True)
    
    # Playing your song
    st.audio("VID_20251231_021044.mp3") 
    st.write("🎵 *Press play for our special song*")

    ny_poem = """
Naya saal, nayi umangein, nayi subah,
Mere har pal mein, har saans mein tum ho, Anika.
Yeh 2026 bhi tumhare naam ho,
Har khushi, har pal, sirf tumhare saath ho.

Tumhari hansi se roshan ho har din,
Tumhari khwahishein sach ho, har din-o-raat.
Dua hai meri, yeh saal laaye beinteha mohabbat,
Aur tumhari zindagi mein bhar de sirf muskurahat.

Har mushkil asaan ho, har sapna pura,
Humara saath yunhi bana rahe, hamesha gehra.
Tumhara haath mere haath mein ho,
Bas isi khwahish ke saath, Happy New Year, My Love!
    """
    st.markdown(f"<p class='poem-text'>{ny_poem}</p>", unsafe_allow_html=True)

    st.divider()
    
    wish = st.text_input("Make a 2026 wish...", placeholder="Type it here...")
    if wish: st.success("Your wish is sent to the stars! ✨")
    
    with st.expander("🎈 A tiny secret for you..."):
        st.write("I loved you in 2025, but I promise to love you even more in 2026. You are my home. ❤️")

    if st.button("Restart Our Story"):
        st.session_state.score = 0
        st.session_state.page = "welcome"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
