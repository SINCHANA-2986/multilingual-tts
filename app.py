import streamlit as st
from TTS.api import TTS

# Page config
st.set_page_config(
    page_title="Multilingual Expressive TTS",
    page_icon="🎙️",
    layout="centered"
)

# Load XTTS model
xtts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

language_map = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "en",
    "Telugu": "en",
    "Tamil": "en",
    "Malayalam": "en"
}

tone_settings = {
    "Normal": {"temperature": 0.65, "speed": 1.0},
    "Happy": {"temperature": 0.9, "speed": 1.1},
    "Sad": {"temperature": 0.4, "speed": 0.85},
    "Excited": {"temperature": 1.0, "speed": 1.2}
}

# Header
st.title("🎙️ Multilingual Expressive Human-like TTS")
st.markdown("Convert text into **natural, expressive speech** in multiple languages.")

# Sidebar
st.sidebar.header("⚙ Settings")
language = st.sidebar.selectbox(
    "🌍 Select Language",
    list(language_map.keys())
)

tone = st.sidebar.selectbox(
    "🎭 Select Tone",
    ["Normal", "Happy", "Sad", "Excited"]
)

# Main input box
st.subheader("✍ Enter Text")
text = st.text_area(
    "",
    placeholder="Type your text here..."
)

# Generate button
if st.button("🔊 Generate Speech"):

    if text.strip() == "":
        st.error("⚠ Please enter some text.")
    else:
        with st.spinner("Generating speech..."):
            output_path = "generated.wav"

            xtts.tts_to_file(
                text=text,
                file_path=output_path,
                speaker_wav="sample.wav",
                language=language_map[language],
                temperature=tone_settings[tone]["temperature"],
                speed=tone_settings[tone]["speed"]
            )

        st.success("✅ Speech generated successfully!")

        st.audio(output_path)

        # Download button
        with open(output_path, "rb") as file:
            st.download_button(
                label="⬇ Download Audio",
                data=file,
                file_name="generated.wav",
                mime="audio/wav"
            )

# Footer
st.markdown("---")
st.caption("Built with Coqui XTTS + Streamlit | Offline Human-like Multilingual TTS")
