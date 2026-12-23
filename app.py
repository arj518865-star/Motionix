
import streamlit as st
import random
import os
import math
import tempfile
import textwrap
import numpy as np
import imageio.v2 as imageio

from PIL import Image, ImageDraw, ImageFont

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
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.title("🎬 MOTIONIX")
st.subheader("AI Video & Animation Studio")

# ---------------- MENU ----------------

page = st.sidebar.radio(
    "🎥 MOTIONIX MENU",
    [
        "Home",
        "Story Generator",
        "Video Generator",
        "Animation Studio",
        "Audio Studio",
        "Export"
    ]
)

# ---------------- VIDEO ENGINE ----------------

def make_video(prompt, style, ratio, seconds):

    sizes = {
        "9:16": (480, 854),
        "16:9": (854, 480),
        "1:1": (640, 640)
    }

    width, height = sizes[ratio]
    fps = 12
    total_frames = seconds * fps

    temp = tempfile.NamedTemporaryFile(
        suffix=".mp4", delete=False
    )
    path = temp.name
    temp.close()

    try:
        writer = imageio.get_writer(
            path,
            fps=fps,
            codec="libx264",
            quality=7,
            macro_block_size=1
        )

        for frame_no in range(total_frames):

            t = frame_no / fps

            # Animated sky background
            sky = np.zeros(
                (height, width, 3), dtype=np.uint8
            )

            for y in range(height):
                blend = y / height
                sky[y, :, 0] = int(35 + 65 * blend)
                sky[y, :, 1] = int(45 + 35 * blend)
                sky[y, :, 2] = int(110 + 50 * blend)

            img = Image.fromarray(sky)
            draw = ImageDraw.Draw(img)

            # Sun
            sun_x = int(width * 0.78)
            sun_y = int(height * 0.19)

            draw.ellipse(
                (sun_x-35, sun_y-35,
                 sun_x+35, sun_y+35),
                fill=(255, 220, 100)
            )

            # Clouds
            for i in range(3):
                cx = int(
                    (width * (0.15 + i * 0.3)
                     + t * 12) % (width + 100)
                )
                cy = int(height * (0.15 + i * 0.08))

                draw.ellipse(
                    (cx-35, cy-15, cx+35, cy+15),
                    fill=(235, 235, 250)
                )

            # Town buildings
            ground = int(height * 0.70)

            building_colors = [
                (105, 85, 170),
                (80, 120, 180),
                (150, 90, 145),
                (85, 105, 155)
            ]

            for i in range(5):
                bx = i * (width // 5)
                bw = width // 5 - 5
                bh = int(height * (0.19 + (i % 2) * 0.08))

                draw.rectangle(
                    (bx, ground-bh, bx+bw, ground),
                    fill=building_colors[i % 4]
                )

                # Windows
                for wy in range(ground-bh+15, ground-10, 30):
                    draw.rectangle(
                        (bx+12, wy, bx+25, wy+15),
                        fill=(255, 220, 120)
                    )

            # Road and grass
            draw.rectangle(
                (0, ground, width, height),
                fill=(45, 125, 75)
            )

            road_y = int(height * 0.83)

            draw.rectangle(
                (0, road_y, width, height),
                fill=(55, 55, 70)
            )

            draw.line(
                (0, road_y+35, width, road_y+35),
                fill=(245, 220, 130),
                width=4
            )

            # Moving character
            center_x = int(
                width * 0.5
                + math.sin(t * 2) * width * 0.25
            )

            center_y = int(height * 0.72)
            bounce = int(abs(math.sin(t * 7)) * 9)

            head = 28
            body_top = center_y - 65 + bounce

            # Character shadow
            draw.ellipse(
                (center_x-32, center_y+30,
                 center_x+32, center_y+43),
                fill=(30, 55, 45)
            )

            # Legs
            draw.line(
                (center_x-10, center_y,
                 center_x-18, center_y+32),
                fill=(30, 30, 55),
                width=10
            )

            draw.line(
                (center_x+10, center_y,
                 center_x+18, center_y+32),
                fill=(30, 30, 55),
                width=10
            )

            # Body
            draw.rounded_rectangle(
                (center_x-22, body_top,
                 center_x+22, center_y+5),
                radius=9,
                fill=(random.choice([
                    (240, 80, 90),
                    (70, 150, 245),
                    (120, 210, 130)
                ])),
            )

            # Head
            draw.ellipse(
                (center_x-head, body_top-55,
                 center_x+head, body_top+1),
                fill=(255, 205, 165)
            )

            # Eyes
            draw.ellipse(
                (center_x-13, body_top-35,
                 center_x-7, body_top-29),
                fill=(20, 20, 20)
            )

            draw.ellipse(
                (center_x+7, body_top-35,
                 center_x+13, body_top-29),
                fill=(20, 20, 20)
            )

            # Video title
            try:
                font = ImageFont.truetype(
                    "DejaVuSans-Bold.ttf", 22
                )
            except OSError:
                font = ImageFont.load_default()

            title = prompt[:65]

            draw.rounded_rectangle(
                (15, 15, width-15, 85),
                radius=12,
                fill=(15, 15, 35)
            )

            draw.text(
                (28, 35),
                title,
                font=font,
                fill=(255, 255, 255)
            )

            # Style label
            draw.text(
                (20, height-35),
                f"MOTIONIX | {style}",
                font=font,
                fill=(255, 255, 255)
            )

            writer.append_data(np.asarray(img))

        writer.close()

        with open(path, "rb") as f:
            video_data = f.read()

        return video_data

    finally:
        if os.path.exists(path):
            os.remove(path)


# ---------------- HOME ----------------

if page == "Home":

    st.header("Welcome to MOTIONIX")

    st.write("""
    Create animated stories and short videos.

    - Story ideas
    - Animated video creation
    - Character movement
    - Vertical social videos
    - MP4 export
    """)

    st.success("MOTIONIX video engine is ready to test.")

# ---------------- STORY GENERATOR ----------------

elif page == "Story Generator":

    st.header("💡 Story Generator")

    genre = st.selectbox(
        "Genre",
        ["Comedy", "Drama", "Mystery", "Fantasy"]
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
        st.session_state.idea = random.choice(
            ideas[genre]
        )

    if "idea" in st.session_state:
        st.success(st.session_state.idea)

# ---------------- VIDEO GENERATOR ----------------

elif page == "Video Generator":

    st.header("🎥 MOTIONIX Video Generator")

    prompt = st.text_area(
        "Describe your video",
        placeholder="A funny adventure in a colorful Roblox-inspired town..."
    )

    style = st.selectbox(
        "Visual style",
        ["2D Cartoon", "3D Inspired", "Anime Inspired"]
    )

    ratio = st.selectbox(
        "Video format",
        ["9:16", "16:9", "1:1"]
    )

    seconds = st.selectbox(
        "Duration",
        [5, 10, 15]
    )

    if st.button("🚀 Generate Video"):

        if not prompt.strip():
            st.warning("Please enter a video description.")

        else:
            progress = st.progress(0)
            status = st.empty()

            try:
                status.write("Creating your animated video...")

                video = make_video(
                    prompt,
                    style,
                    ratio,
                    seconds
                )

                st.session_state.generated_video = video
                st.session_state.video_name = "motionix_video.mp4"

                progress.progress(100)
                status.success("Your video has been created!")

            except Exception as e:
                st.error(f"Video generation failed: {e}")

    if "generated_video" in st.session_state:

        st.subheader("Your Generated Video")

        st.video(st.session_state.generated_video)

        st.download_button(
            "📥 Download MP4",
            data=st.session_state.generated_video,
            file_name="motionix_video.mp4",
            mime="video/mp4"
        )

# ---------------- ANIMATION STUDIO ----------------

elif page == "Animation Studio":

    st.header("🎨 Animation Studio")

    st.write(
        "The first engine currently creates "
        "a moving cartoon character in a town."
    )

    st.info(
        "More character designs and animation styles "
        "will be added in later versions."
    )

# ---------------- AUDIO STUDIO ----------------

elif page == "Audio Studio":

    st.header("🎙️ Audio Studio")

    st.info(
        "Voice generation, dialogue and music "
        "will be added in a later version."
    )

# ---------------- EXPORT ----------------

elif page == "Export":

    st.header("📥 Export Studio")

    if "generated_video" in st.session_state:

        st.video(st.session_state.generated_video)

        st.download_button(
            "Download MP4",
            st.session_state.generated_video,
            file_name="motionix_video.mp4",
            mime="video/mp4"
        )

    else:
        st.info("Generate a video first.")

# ---------------- FOOTER ----------------

st.divider()
st.caption("MOTIONIX AI Studio | Video Engine Prototype")
