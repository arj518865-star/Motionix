
import streamlit as st
import random
import os
import requests

st.set_page_config(
    page_title="MOTIONIX AI Studio",
    page_icon="🎬",
    layout="wide"
)

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10101c, #211638);
    color: white;
}
h1, h2, h3 {
    color: white;
}
.stButton button {
    background: linear-gradient(90deg,#7657ff,#bd4cff);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title("🎬 MOTIONIX")
st.subheader("AI Video & Animation Studio")
st.write("Create stories, characters, animations and cinematic video concepts.")

# ---------------- SIDEBAR ----------------

st.sidebar.title("🎥 MOTIONIX MENU")
page = st.sidebar.radio(
    "Studio",
    [
        "Home",
        "Story Generator",
        "Video Generator",
        "Animation Studio",
        "Audio Studio",
        "Export"
    ]
)

# ---------------- STORY LIBRARY ----------------

story_ideas = {
    "Comedy": [
        "The Wrong Hero",
        "The Unexpected Millionaire",
        "My Pet Is Smarter Than Me"
    ],
    "Drama": [
        "The Last Promise",
        "One More Chance",
        "A Letter From the Past"
    ],
    "Mystery": [
        "The Shadow in the Rain",
        "The Town Where Nobody Sleeps",
        "The Secret Door"
    ],
    "Fantasy": [
        "The Last Dragon",
        "The Hidden Kingdom",
        "The Boy Who Found Another World"
    ]
}

# ---------------- HOME ----------------

if page == "Home":

    st.header("Welcome to MOTIONIX")

    st.markdown("""
    ### Your creative tools

    - 💡 AI story ideas
    - ✍️ Story and screenplay creation
    - 🎨 2D, 3D, Anime and Realistic styles
    - 🎥 AI video generation connection
    - 🎙️ Voice and sound planning
    - 📱 TikTok, Reels and Shorts formats
    """)

    st.success("Your personal creative studio is ready.")

# ---------------- STORY GENERATOR ----------------

elif page == "Story Generator":

    st.header("💡 AI Story Creator")

    genre = st.selectbox(
        "Choose genre",
        list(story_ideas.keys())
    )

    if st.button("🎲 Suggest a Story"):
        st.session_state.idea = random.choice(story_ideas[genre])

    if "idea" in st.session_state:
        st.success(st.session_state.idea)

    custom = st.text_area(
        "Or write your own story idea",
        placeholder="A student discovers a mysterious power..."
    )

    style = st.selectbox(
        "Visual style",
        ["3D Animation", "2D Animation", "Anime", "Realistic"]
    )

    tone = st.selectbox(
        "Story tone",
        ["Funny", "Emotional", "Suspenseful", "Inspirational", "Epic"]
    )

    duration = st.selectbox(
        "Duration",
        ["15 seconds", "30 seconds", "60 seconds", "3 minutes"]
    )

    if st.button("✨ Create Story Plan"):

        title = custom.strip()

        if not title:
            title = st.session_state.get(
                "idea", "The Unexpected Adventure"
            )

        screenplay = f"""
MOTIONIX SCREENPLAY

TITLE: {title}
GENRE: {genre}
STYLE: {style}
TONE: {tone}
DURATION: {duration}

SCENE 1 — HOOK
Open with a surprising visual moment that catches attention.

SCENE 2 — INTRODUCTION
Introduce the main character and their world.

SCENE 3 — CONFLICT
A major problem changes the character's plans.

SCENE 4 — TWIST
Reveal an unexpected discovery.

SCENE 5 — ENDING
Finish with an emotional, funny or memorable payoff.
"""

        st.session_state.screenplay = screenplay
        st.text_area(
            "Generated screenplay",
            screenplay,
            height=350
        )

        st.download_button(
            "Download Screenplay",
            screenplay,
            file_name="motionix_screenplay.txt"
        )

# ---------------- VIDEO GENERATOR ----------------

elif page == "Video Generator":

    st.header("🎥 AI Video Generator")

    prompt = st.text_area(
        "Describe the video you want",
        placeholder="A cinematic anime scene of a hero discovering a hidden city..."
    )

    col1, col2 = st.columns(2)

    with col1:
        video_style = st.selectbox(
            "Video style",
            ["Anime", "3D", "2D", "Realistic"]
        )

        ratio = st.selectbox(
            "Aspect ratio",
            ["9:16", "16:9", "1:1"]
        )

    with col2:
        seconds = st.selectbox(
            "Video duration",
            [5, 10, 15]
        )

        quality = st.selectbox(
            "Quality",
            ["Standard", "High"]
        )

    st.info(
        "The video model must be connected before this feature can render an MP4."
    )

    if st.button("🚀 Generate AI Video"):

        if not prompt.strip():
            st.warning("Please describe your video first.")

        else:
            st.session_state.video_prompt = prompt
            st.warning(
                "No video-generation API is configured yet. "
                "Next, connect a supported model to render this prompt."
            )

# ---------------- ANIMATION STUDIO ----------------

elif page == "Animation Studio":

    st.header("🎨 Animation Studio")

    character = st.text_area(
        "Describe your character",
        placeholder="A young adventurer with a red jacket..."
    )

    animation_style = st.selectbox(
        "Animation type",
        ["Anime", "3D Animation", "2D Cartoon", "Realistic"]
    )

    movement = st.selectbox(
        "Movement",
        [
            "Walking",
            "Running",
            "Talking",
            "Fighting choreography",
            "Dancing",
            "Flying"
        ]
    )

    camera = st.selectbox(
        "Camera",
        [
            "Close-up",
            "Wide shot",
            "Tracking shot",
            "Cinematic angle"
        ]
    )

    if st.button("Create Animation Prompt"):

        animation_prompt = f"""
Character: {character}
Style: {animation_style}
Movement: {movement}
Camera: {camera}

Create a visually consistent animated scene.
Keep the character's appearance consistent.
Use natural movement and cinematic composition.
"""

        st.code(animation_prompt)
        st.download_button(
            "Download Animation Prompt",
            animation_prompt,
            file_name="motionix_animation_prompt.txt"
        )

# ---------------- AUDIO STUDIO ----------------

elif page == "Audio Studio":

    st.header("🎙️ Audio Studio")

    dialogue = st.text_area(
        "Write dialogue or narration"
    )

    voice = st.selectbox(
        "Voice style",
        ["Natural", "Deep", "Energetic", "Narrator"]
    )

    language = st.selectbox(
        "Language",
        ["English", "Filipino", "Bisaya", "Taglish"]
    )

    music = st.selectbox(
        "Background music mood",
        ["Epic", "Funny", "Emotional", "Suspenseful", "Calm"]
    )

    if st.button("Prepare Audio Plan"):

        st.success("Audio production plan created.")

        st.write("Voice:", voice)
        st.write("Language:", language)
        st.write("Music:", music)
        st.write("Dialogue:", dialogue)

        st.caption(
            "Audio playback and voice generation require a connected audio engine."
        )

# ---------------- EXPORT ----------------

elif page == "Export":

    st.header("📥 Export Studio")

    st.write("Your finished videos will appear here once the video engine is connected.")

    st.info(
        "Supported target formats: MP4, vertical 9:16, landscape 16:9 and square 1:1."
    )

    if "screenplay" in st.session_state:
        st.download_button(
            "Download Latest Screenplay",
            st.session_state.screenplay,
            file_name="motionix_screenplay.txt"
        )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "MOTIONIX AI Studio | Personal Creative Project"
)
