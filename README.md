```html
<div align="center">
  <img src="[https://capsule-render.vercel.app/render?type=soft&color=auto&height=200&section=header&text=JARVIS%20AI&fontSize=90](https://capsule-render.vercel.app/render?type=soft&color=auto&height=200&section=header&text=JARVIS%20AI&fontSize=90)" alt="header" />

  <h1>🎙️ Jarvis AI Assistant</h1>

  <p>
    <img src="[https://img.shields.io/badge/Python-3.12.3-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12.3-blue?style=for-the-badge&logo=python&logoColor=white)" alt="python" />
    <img src="[https://img.shields.io/badge/Status-Active-success?style=for-the-badge](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)" alt="status" />
    <img src="[https://img.shields.io/badge/License-Educational-orange?style=for-the-badge](https://img.shields.io/badge/License-Educational-orange?style=for-the-badge)" alt="license" />
  </p>

  <p align="center">
    A sophisticated Python-based voice assistant designed for seamless web automation and media control.
  </p>
</div>

---

### 🚀 Key Features

*   **Wake Word Detection** – Responds instantly to the "Jarvis" wake word.
*   **Neural Voice Synthesis** – Clear communication via the `pyttsx4` engine.
*   **Web Automation** – Instant access to Google, Facebook, Instagram, and YouTube.
*   **YouTube Media Engine** – Advanced song searching and playback using `yt-dlp`.
*   **Ambient Noise Calibration** – Self-adjusting microphone sensitivity for high accuracy.

---

### 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.12.3 |
| **Speech-to-Text** | Google Speech API (`SpeechRecognition`) |
| **Text-to-Speech** | `pyttsx4` |
| **Media Extraction** | `yt-dlp` |
| **Audio Interface** | `PyAudio` |

---

### 📦 Installation & Setup

1. **Clone the Project**
   ```bash
   git clone https://github.com/SaujanPdl/Jarvis_Project.git
   cd Jarvis_Project

2. **Initialize Environment**

```python -m venv venv
.\venv\Scripts\activate```

3. Install Dependencies
```
pip install -r req.txt ```

**🎙️ Usage Guide**
Step 1: Run python main.py and wait for the "Initializing" prompt.

Step 2: Say "Jarvis" to wake the system.

Step 3: Issue a command once you hear the response.

Sample Commands:

"Open Google"

"Play K Garu"

"Exit"