# 🎙️ Multilingual Expressive Text-to-Speech System

An open-source, locally executable **multilingual Text-to-Speech (TTS) application** built using **Coqui XTTS v2** and **Streamlit**. The application converts text into natural-sounding speech and uses a reference audio sample for speaker-conditioned voice generation.

## ✨ Features

* 🎙️ Natural and expressive text-to-speech generation
* 🌍 Multilingual speech synthesis
* 🗣️ Speaker-conditioned generation using a reference `.wav` file
* 💻 Local inference after initial model setup
* 🔒 No commercial TTS APIs required
* 🎧 Built-in audio playback through Streamlit
* 🖥️ Simple and intuitive web interface
* 📁 WAV audio generation

## 🌐 Language Support

The application interface provides options for:

* English
* Hindi
* Kannada
* Telugu
* Tamil
* Malayalam

> **Note:** XTTS v2 does not natively support all of the regional languages exposed by the interface. English and Hindi use supported XTTS language configurations, while unsupported regional languages require approximation/transliteration strategies and may have reduced pronunciation accuracy. This limitation is discussed in the project report.

## 🛠️ Tech Stack

| Technology          | Purpose                                   |
| ------------------- | ----------------------------------------- |
| Python              | Core application development              |
| Coqui TTS / XTTS v2 | Speech synthesis and speaker conditioning |
| Streamlit           | Interactive web interface                 |
| PyTorch             | Deep-learning inference                   |
| FFmpeg              | Audio conversion/preprocessing            |

## 🧠 Model

The project uses:

`tts_models/multilingual/multi-dataset/xtts_v2`

XTTS v2 was selected because it provides multilingual speech synthesis and speaker-conditioned generation using a short reference recording.

A reference audio file such as `sample.wav` is supplied to the model through `speaker_wav`.

## 🏗️ System Workflow

```text
User enters text
        ↓
Selects language
        ↓
Streamlit application
        ↓
Language mapping
        ↓
XTTS v2
     ↙      ↘
Input Text   Reference Voice
              (sample.wav)
        ↓
Speech Synthesis
        ↓
generated.wav
        ↓
Streamlit Audio Player
```

## 📂 Project Structure

```text
multilingual-tts/
│
├── app.py
├── README.md
├── requirements.txt
├── report.pdf
├── demo.mov
└── .gitignore
```

### `app.py`

Contains the main application logic including:

* Streamlit UI
* Text input
* Language selection
* XTTS model initialization
* Speech generation
* Audio playback

### `requirements.txt`

Contains the Python dependencies required to reproduce the environment.

### `report.pdf`

Contains the project report covering model selection, architecture, regional-language challenges, performance, and audio-quality observations.

### `demo.mov`

Screen recording demonstrating the application workflow.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/SINCHANA-2986/multilingual-tts.git
cd multilingual-tts
```

### 2. Create a virtual environment

Python 3.11 is recommended.

```bash
python3.11 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 📥 Model Setup

The application uses the XTTS v2 model:

```text
tts_models/multilingual/multi-dataset/xtts_v2
```

On the first run, the required model files may need to be downloaded and cached locally.

After the model and required dependencies are available locally, inference can be performed without relying on a commercial cloud TTS API.

## 🎤 Reference Voice

Place a clean reference recording in the project directory as:

```text
sample.wav
```

A short, clear recording with minimal background noise generally provides better speaker conditioning.

## ▶️ Running the Application

Activate the virtual environment and run:

```bash
python -m streamlit run app.py
```

Then open the local Streamlit address shown in the terminal, typically:

```text
http://localhost:8501
```

## 🔄 Application Flow

1. Enter the text to synthesize.
2. Select the target language.
3. Click **Generate Speech**.
4. XTTS processes the text with the reference speaker audio.
5. The generated speech is saved as `generated.wav`.
6. The result can be played through the Streamlit interface.

## ⚠️ Challenges & Limitations

### Regional Language Pronunciation

A major challenge was handling Kannada and Telugu because they are not natively supported by the XTTS v2 configuration used in this project.

For unsupported regional languages, phonetic/transliteration-based approximations can be used. However, pronunciation may not always be equivalent to a model trained natively on those languages.

### Inference Time

Speech generation can take longer when running locally on CPU hardware. Execution time depends on:

* Input length
* Hardware
* Model initialization
* Speaker conditioning
* Available CPU/GPU resources

### Dependency Compatibility

During development, compatibility issues were encountered between packages such as Coqui TTS, Streamlit, pandas and related dependencies. A Python virtual environment and pinned dependencies were used to create a reproducible setup.

## 📊 Results

The system successfully demonstrates:

* Local multilingual TTS inference
* Speaker-conditioned speech generation
* Interactive language selection
* Audio generation and playback
* A complete Streamlit-based TTS workflow

Supported XTTS languages generally provide better pronunciation and naturalness. Regional languages outside XTTS's native language set remain an area for further improvement.

## 🚀 Future Improvements

* Fine-tuned Kannada and Telugu TTS models
* Native regional-language pronunciation
* Emotion controls such as Happy, Sad, Angry and Whisper
* Speech speed and pitch controls
* User-uploaded reference voices
* MP3 export
* GPU/MPS acceleration
* Model caching and inference optimization
* Automatic language detection

## 🎥 Demo

A demonstration video is included in the repository as `demo.mov`.

It demonstrates:

* Text input
* Language selection
* Speech generation
* Generated audio playback

## 📄 Project Report

A detailed 1–2 page technical report is available as `report.pdf`.

## 👩‍💻 Author

**Sinchana Shekhar**

GitHub: SINCHANA-2986

---

⭐ If you found this project useful, feel free to explore the repository.
