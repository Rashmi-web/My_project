import streamlit as st
import torchaudio
import tempfile

st.set_page_config(page_title="Deep Learning ALM Interface", layout="centered")

st.title("🎧 Audio Language Model Interface")
st.write("""
Upload an audio file containing speech and non-speech sounds.  
The ALM model will listen, think, and jointly understand the entire audio scene — recognizing speech text, audio events, speaker changes, paralinguistic cues, and provide reasoning.
""")

uploaded_file = st.file_uploader("Upload Audio File (wav, mp3, m4a)", type=["wav","mp3","m4a"])

if uploaded_file is not None:
    # Save to temporary file for torchaudio loading
    with tempfile.NamedTemporaryFile(delete=True, suffix=".wav") as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_file.flush()

        # Load audio from temp file
        waveform, sample_rate = torchaudio.load(tmp_file.name)

        # Display audio player
        st.audio(uploaded_file)

        # Plot audio waveform
        st.subheader("Audio Waveform")
        st.line_chart(waveform[0].numpy())

    # Simulated ALM inference output — Replace with your ALM model's real output
    st.subheader("ALM Inference Result")
    st.markdown("""
    **Speech recognized:** "The person arrived at the airport."

    **Non-speech sounds detected:** subway, airplane engines, vehicle horn, announcements.

    **Speaker diarization detected:** multiple speakers, including announcements.

    **Paralinguistic cues:** slight nervousness and hesitation.

    **Reasoning:** The environment suggests the person is in an airport boarding or waiting area near highways.
    """)
else:
    st.info("Please upload an audio file to analyze.")
