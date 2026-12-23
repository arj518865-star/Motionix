
import streamlit as st
import requests
import os
import time

st.set_page_config(
    page_title="MOTIONIX AI Studio",
    page_icon="🎬",
    layout="wide"
)

# -------------------------
# DESIGN
# -------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10051f, #211044, #090912);
    color: white;
}
h1, h2, h3 {
    color: #cba6ff !important;
}
.stButton>button {
    background: #8b35e8;
    color: white;
    border-radius: 12px;
    border: none;
    height: 45px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# SIDEBAR
# -------------------------

st.sidebar.title("🎬 MOTIONIX")
page = st.sidebar.radio(
    "Navigation",
    ["Home", "Text to Video", "Video Library", "Settings"]
)

# -------------------------
# HOME
# -------------------------

if page == "Home":

    st.title("🎬 MOTIONIX AI STUDIO")
    st.subheader("Turn your imagination into videos.")

    st.info(
        "Create cinematic videos from text prompts "
        "using an AI video-generation model."
    )

    st.markdown("""
    ### Features
    - Text to Video
    - Cinematic scenes
    - 3D animation concepts
    - Anime and cartoon concepts
    - Story-based video prompts
    """)

# -------------------------
# TEXT TO VIDEO
# -------------------------

elif page == "Text to Video":

    st.title("🎥 Text to Video Generator")

    prompt = st.text_area(
        "Describe the video you want",
        placeholder="Example: A cinematic scene of a futuristic city at night, with flying cars and realistic camera movement...",
        height=150
    )

    negative_prompt = st.text_input(
        "Things to avoid",
        "blurry, distorted, low quality, frozen movement"
    )

    col1, col2 = st.columns(2)

    with col1:
        style = st.selectbox(
            "Video Style",
            [
                "Realistic",
                "Cinematic",
                "3D Animation",
                "Anime",
                "Cartoon",
                "Fantasy",
                "Science Fiction"
            ]
        )

        duration = st.selectbox(
            "Duration",
            ["5 seconds", "10 seconds"]
        )

    with col2:
        ratio = st.selectbox(
            "Aspect Ratio",
            ["16:9 Landscape", "9:16 Portrait", "1:1 Square"]
        )

        quality = st.selectbox(
            "Quality",
            ["Standard", "High"]
        )

    st.markdown("---")

    st.subheader("AI Model Connection")

    token = st.text_input(
        "Hugging Face API Token",
        type="password",
        help="Enter your own Hugging Face access token."
    )

    model = st.text_input(
        "Model ID",
        "Wan-AI/Wan2.1-T2V-1.3B"
    )

    if st.button("🚀 GENERATE VIDEO", use_container_width=True):

        if not prompt.strip():
            st.warning("Please describe your video first.")

        elif not token:
            st.warning("Enter your Hugging Face API token first.")

        else:
            st.info("Preparing your video request...")

            full_prompt = (
                f"{prompt}. Style: {style}. "
                f"Aspect ratio: {ratio}. "
                f"High-quality video, smooth natural motion."
            )

            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }

            payload = {
                "inputs": full_prompt,
                "parameters": {
                    "negative_prompt": negative_prompt
                }
            }

            api_url = (
                "https://router.huggingface.co/hf-inference/models/"
                + model
            )

            try:
                response = requests.post(
                    api_url,
                    headers=headers,
                    json=payload,
                    timeout=600
                )

                if response.status_code == 200:

                    if "video" in response.headers.get(
                        "content-type", ""
                    ) or response.content[:4] == b"\x00\x00\x00\x18":

                        os.makedirs("generated_videos", exist_ok=True)

                        filename = (
                            f"generated_videos/video_"
                            f"{int(time.time())}.mp4"
                        )

                        with open(filename, "wb") as file:
                            file.write(response.content)

                        st.success("Video generated!")

                        st.video(filename)

                        with open(filename, "rb") as file:
                            st.download_button(
                                "⬇ Download Video",
                                file,
                                file_name="motionix_video.mp4",
                                mime="video/mp4"
                            )

                    else:
                        st.error(
                            "The model returned a response "
                            "that was not an MP4 video. "
                            "Check model compatibility."
                        )

                else:
                    st.error(
                        f"Generation failed: "
                        f"{response.status_code}"
                    )
                    st.code(response.text[:2000])

            except requests.exceptions.RequestException as error:
                st.error(f"Connection error: {error}")

# -------------------------
# VIDEO LIBRARY
# -------------------------

elif page == "Video Library":

    st.title("📁 My Video Library")

    folder = "generated_videos"

    if os.path.exists(folder):

        videos = [
            f for f in os.listdir(folder)
            if f.endswith(".mp4")
        ]

        if videos:
            for video in videos:
                path = os.path.join(folder, video)
                st.write(video)
                st.video(path)

        else:
            st.info("Your video library is empty.")

    else:
        st.info("No generated videos yet.")

# -------------------------
# SETTINGS
# -------------------------

elif page == "Settings":

    st.title("⚙️ Settings")

    st.write("MOTIONIX AI Studio")

    st.write("Video generation settings")

    st.info(
        "The selected model must support video generation "
        "through the connected inference provider."
    )

    st.write("Version 2.0")
