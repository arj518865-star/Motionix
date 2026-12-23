
import streamlit as st
import random
import os
import math
import tempfile
import numpy as np
import imageio.v2 as imageio
from PIL import Image, ImageDraw, ImageFont

st.set_page_config(
    page_title="MOTIONIX AI Studio",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#10101c,#211638);
    color: white;
}
h1,h2,h3 {color:white;}
.stButton button {
    background: linear-gradient(90deg,#7657ff,#bd4cff);
    color:white;
    border-radius:10px;
    font-weight:bold;
    width:100%;
}
</style>
""", unsafe_allow_html=True)

st.title("🎬 MOTIONIX")
st.subheader("Your Personal Video & Animation Studio")

page = st.sidebar.radio(
    "🎥 MOTIONIX MENU",
    [
        "Home",
        "Story Generator",
        "Trending Animation Library",
        "Video Generator",
        "Animation Studio",
        "Audio Studio",
        "Export"
    ]
)

TRENDS = {
    "Roblox - In This Town": "A group of friends living in a colorful game-inspired town. Create funny situations, unexpected events and entertaining roleplay.",
    "Roblox - School Life": "A school adventure with classmates, funny teachers and unexpected situations.",
    "Roblox - Rich vs Poor": "A fictional comedy about two neighbors with different lifestyles.",
    "Roblox Comedy": "A funny game-inspired story with humorous characters.",
    "Anime Trends": "An original anime-inspired scene with expressive characters.",
    "3D Animation": "A colorful animated adventure with expressive characters.",
    "POV Trends": "A relatable first-person story with an unexpected twist.",
    "Realistic Animation": "A cinematic story with realistic visual direction."
}

def get_font(size):
    try:
        return ImageFont.truetype("DejaVuSans-Bold.ttf", size)
    except OSError:
        return ImageFont.load_default()

# VIDEO ENGINE: PROGRAMMED 2D ANIMATION

def make_video(prompt, style, ratio, seconds):

    sizes = {
        "9:16": (480, 854),
        "16:9": (854, 480),
        "1:1": (640, 640)
    }

    width, height = sizes[ratio]
    fps = 12
    total_frames = seconds * fps

    font = get_font(18)
    small_font = get_font(12)

    character_color = random.choice([
        (235,75,100),
        (70,145,240),
        (100,200,125)
    ])

    temp = tempfile.NamedTemporaryFile(
        suffix=".mp4", delete=False
    )
    path = temp.name
    temp.close()

    writer = None

    try:
        writer = imageio.get_writer(
            path,
            fps=fps,
            codec="libx264",
            quality=7,
            macro_block_size=2
        )

        for frame_no in range(total_frames):

            t = frame_no / fps

            sky = np.zeros(
                (height,width,3), dtype=np.uint8
            )

            for y in range(height):
                blend = y / height
                sky[y,:,0] = int(35 + 65*blend)
                sky[y,:,1] = int(45 + 35*blend)
                sky[y,:,2] = int(110 + 50*blend)

            img = Image.fromarray(sky)
            draw = ImageDraw.Draw(img)

            # Sun
            sx = int(width*.78)
            sy = int(height*.19)

            draw.ellipse(
                (sx-35,sy-35,sx+35,sy+35),
                fill=(255,220,100)
            )

            # Clouds
            for i in range(3):
                cx = int(
                    (width*(.15+i*.3)+t*12)
                    % (width+100)
                )
                cy = int(height*(.15+i*.08))

                draw.ellipse(
                    (cx-35,cy-15,cx+35,cy+15),
                    fill=(235,235,250)
                )

            # Buildings
            ground = int(height*.70)

            colors = [
                (105,85,170),
                (80,120,180),
                (150,90,145),
                (85,105,155)
            ]

            for i in range(5):
                bx = i*(width//5)
                bw = width//5-5
                bh = int(
                    height*(.19+(i%2)*.08)
                )

                draw.rectangle(
                    (bx,ground-bh,bx+bw,ground),
                    fill=colors[i%4]
                )

                for wy in range(
                    ground-bh+15,ground-10,30
                ):
                    draw.rectangle(
                        (bx+12,wy,bx+25,wy+15),
                        fill=(255,220,120)
                    )

            # Ground and road
            draw.rectangle(
                (0,ground,width,height),
                fill=(45,125,75)
            )

            road_y = int(height*.83)

            draw.rectangle(
                (0,road_y,width,height),
                fill=(55,55,70)
            )

            draw.line(
                (0,road_y+35,width,road_y+35),
                fill=(245,220,130),
                width=4
            )

            # Moving character
            center_x = int(
                width*.5 + math.sin(t*2)*width*.25
            )

            center_y = int(height*.72)
            bounce = int(abs(math.sin(t*7))*9)
            body_top = center_y-65+bounce

            draw.ellipse(
                (center_x-32,center_y+30,
                 center_x+32,center_y+43),
                fill=(30,55,45)
            )

            # Legs
            draw.line(
                (center_x-10,center_y,
                 center_x-18,center_y+32),
                fill=(30,30,55),width=10
            )

            draw.line(
                (center_x+10,center_y,
                 center_x+18,center_y+32),
                fill=(30,30,55),width=10
            )

            # Body
            draw.rounded_rectangle(
                (center_x-22,body_top,
                 center_x+22,center_y+5),
                radius=9,
                fill=character_color
            )

            # Head
            draw.ellipse(
                (center_x-28,body_top-55,
                 center_x+28,body_top+1),
                fill=(255,205,165)
            )

            # Eyes
            for ex in [-13,7]:
                draw.ellipse(
                    (center_x+ex,body_top-35,
                     center_x+ex+6,body_top-29),
                    fill=(20,20,20)
                )

            # Video title
            draw.rounded_rectangle(
                (10,10,width-10,85),
                radius=12,
                fill=(15,15,35)
            )

            draw.text(
                (20,35),prompt[:65],
                font=font,fill=(255,255,255)
            )

            draw.text(
                (15,height-28),
                f"MOTIONIX | {style}",
                font=small_font,
                fill=(255,255,255)
            )

            writer.append_data(np.asarray(img))

        writer.close()
        writer = None

        with open(path,"rb") as f:
            return f.read()

    finally:
        if writer is not None:
            writer.close()
        if os.path.exists(path):
            os.remove(path)

# HOME

if page == "Home":

    st.header("Welcome to MOTIONIX")

    st.markdown("""
    - 🔥 Trending animation templates
    - 🎮 Roblox-inspired video ideas
    - 🎨 Anime and animation concepts
    - 💡 Story generator
    - 🎥 MP4 video creation
    - 📱 Vertical video formats
    """)

    st.success("MOTIONIX is ready for testing.")

# STORY GENERATOR

elif page == "Story Generator":

    st.header("💡 Story Generator")

    genre = st.selectbox(
        "Genre",
        ["Comedy","Drama","Mystery","Fantasy"]
    )

    ideas = {
        "Comedy": [
            "The Wrong Hero",
            "The Unexpected Millionaire"
        ],
        "Drama": [
            "The Last Promise",
            "One More Chance"
        ],
        "Mystery": [
            "The Secret Town",
            "The Shadow in the Rain"
        ],
        "Fantasy": [
            "The Last Dragon",
            "The Hidden Kingdom"
        ]
    }

    if st.button("Suggest Story"):
        st.session_state.idea = random.choice(ideas[genre])

    if "idea" in st.session_state:
        st.success(st.session_state.idea)

    custom = st.text_area("Your story idea")

    if st.button("Create Story Plan"):

        title = custom.strip() or st.session_state.get(
            "idea","The Unexpected Adventure"
        )

        story = f"""
MOTIONIX STORY
TITLE: {title}
GENRE: {genre}

SCENE 1: HOOK
Introduce an interesting opening.

SCENE 2: INTRODUCTION
Introduce the characters.

SCENE 3: CONFLICT
Something unexpected happens.

SCENE 4: TWIST
Reveal a surprise.

SCENE 5: ENDING
Finish with a memorable moment.
"""

        st.session_state.screenplay = story
        st.text_area("Generated story",story,height=300)

        st.download_button(
            "Download Story",story,
            file_name="motionix_story.txt"
        )

# TREND LIBRARY

elif page == "Trending Animation Library":

    st.header("🔥 Trending Animation Library")

    selected = st.selectbox(
        "Choose a trend",
        list(TRENDS.keys())
    )

    prompt = st.text_area(
        "Customize your video idea",
        value=TRENDS[selected],
        height=160
    )

    duration = st.selectbox(
        "Video duration",
        [15,30,60,90,120],
        index=4
    )

    ratio = st.selectbox(
        "Video format",
        ["9:16","16:9","1:1"]
    )

    if st.button("Use This Trend"):

        st.session_state.trend_prompt = prompt
        st.session_state.trend_duration = duration
        st.session_state.trend_ratio = ratio

        st.success(
            "Trend selected! Open Video Generator."
        )

# VIDEO GENERATOR

elif page == "Video Generator":

    st.header("🎥 MOTIONIX Video Generator")

    prompt = st.text_area(
        "Describe your video",
        value=st.session_state.get("trend_prompt",""),
        placeholder="A funny adventure in a colorful town..."
    )

    styles = [
        "2D Cartoon",
        "3D Inspired",
        "Anime",
        "Realistic"
    ]

    default_style = st.session_state.get(
        "trend_style","2D Cartoon"
    )

    style = st.selectbox(
        "Visual style",
        styles,
        index=styles.index(default_style)
        if default_style in styles else 0
    )

    ratios = ["9:16","16:9","1:1"]

    default_ratio = st.session_state.get(
        "trend_ratio","9:16"
    )

    ratio = st.selectbox(
        "Video format",
        ratios,
        index=ratios.index(default_ratio)
        if default_ratio in ratios else 0
    )

    seconds = st.selectbox(
        "Video duration",
        [15,30,60,90,120],
        index=4
    )

    st.info(
        "This prototype creates programmed 2D animation. "
        "Generative AI video and other visual engines "
        "are not connected yet."
    )

    if st.button("🚀 Generate Video"):

        if not prompt.strip():
            st.warning("Please enter a video description.")
        else:
            progress = st.progress(0)
            status = st.empty()

            try:
                status.write("Rendering your video...")

                video = make_video(
                    prompt,style,ratio,seconds
                )

                st.session_state.generated_video = video
                progress.progress(100)
                status.success("Your MP4 is ready!")

            except Exception as e:
                st.error(f"Generation failed: {e}")

    if "generated_video" in st.session_state:

        st.subheader("Your Generated Video")

        st.video(st.session_state.generated_video)

        st.download_button(
            "📥 Download MP4",
            data=st.session_state.generated_video,
            file_name="motionix_video.mp4",
            mime="video/mp4"
        )

# ANIMATION STUDIO

elif page == "Animation Studio":

    st.header("🎨 Animation Studio")

    character = st.text_area("Describe your character")

    movement = st.selectbox(
        "Character movement",
        ["Walking","Running","Talking","Dancing","Flying"]
    )

    if st.button("Save Character Idea"):
        st.session_state.character = character
        st.session_state.movement = movement
        st.success("Character idea saved.")

# AUDIO STUDIO

elif page == "Audio Studio":

    st.header("🎙️ Audio Studio")

    dialogue = st.text_area("Write dialogue or narration")

    voice = st.selectbox(
        "Voice style",
        ["Natural","Deep","Energetic","Narrator"]
    )

    language = st.selectbox(
        "Language",
        ["English","Filipino","Bisaya","Taglish"]
    )

    music = st.selectbox(
        "Music mood",
        ["Epic","Funny","Emotional","Suspenseful","Calm"]
    )

    if st.button("Prepare Audio Plan"):

        st.session_state.audio_plan = {
            "dialogue": dialogue,
            "voice": voice,
            "language": language,
            "music": music
        }

        st.success("Audio plan saved.")

# EXPORT

elif page == "Export":

    st.header("📥 Export Studio")

    if "generated_video" in st.session_state:

        st.video(st.session_state.generated_video)

        st.download_button(
            "Download MP4",
            data=st.session_state.generated_video,
            file_name="motionix_video.mp4",
            mime="video/mp4"
        )

    else:
        st.info("Generate a video first.")

    if "screenplay" in st.session_state:
        st.download_button(
            "Download Story",
            st.session_state.screenplay,
            file_name="motionix_story.txt"
        )

# FOOTER

st.divider()

st.caption(
    "MOTIONIX AI Studio | Personal Video Creation Project"
)
