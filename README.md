# 💬 The Empathy Engine: Giving AI a Human Voice

---

## 📌 Project Description

The Empathy Engine is an AI-powered voice synthesis system that enhances traditional Text-to-Speech (TTS) by making it emotionally expressive and human-like.

Most TTS systems generate flat, robotic audio. This project solves that problem by:

* Detecting the **emotion** in input text
* Calculating the **intensity** of that emotion
* Dynamically adjusting **voice parameters (rate, pitch, volume)**
* Generating speech that reflects the emotional tone

This allows the system to sound **excited, calm, angry, or sad**, depending on the input.

---

## ⚙️ How the System Works

```
User Input Text
      ↓
Emotion Detection (NLP)
      ↓
Intensity Calculation
      ↓
Emotion → Voice Parameter Mapping
      ↓
Audio Generation (TTS + Processing)
      ↓
Emotionally Expressive Speech Output
```

---

## 🚀 Setup & Installation

Follow these steps to run the project locally:

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/empathy-engine.git
cd empathy-engine
```

---

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available:

```bash
pip install flask gtts pydub
```

---

### 4️⃣ Install FFmpeg (IMPORTANT)

This project uses **pydub**, which requires FFmpeg.

#### Steps:

1. Download FFmpeg from: https://ffmpeg.org/download.html
2. Extract it (e.g., `C:\ffmpeg`)
3. Add this to your system PATH:

   ```
   C:\ffmpeg\bin
   ```

#### Verify installation:

```bash
ffmpeg -version
```

---

### 5️⃣ Run the Application

```bash
python app.py
```

---

### 6️⃣ Open in Browser

```
http://127.0.0.1:5000/
```

---

## 🧠 Design Choices & Logic

### 1. Emotion Detection

The system classifies input text into:

* Joy / Happy
* Anger
* Sadness
* Neutral

This is done using an NLP-based sentiment/emotion detection module.

---

### 2. Intensity Scaling (Core Concept)

Each input text is assigned an **intensity score (0 to 1)**:

* Low intensity → subtle voice change
* High intensity → strong emotional expression

#### Example:

* “This is good” → Low intensity
* “THIS IS AMAZING!!!” → High intensity

---

### 3. Emotion → Voice Parameter Mapping

The system dynamically adjusts:

| Parameter        | Description                     |
| ---------------- | ------------------------------- |
| **Rate (Speed)** | Controls how fast the speech is |
| **Pitch**        | Controls voice tone             |
| **Volume**       | Controls loudness               |

---

### 4. Mapping Logic

#### 😊 Joy / Happy

* Faster speech
* Higher pitch
* Louder volume

```
speed = 1.0 + (0.5 * intensity)
pitch = 0.1 + (0.4 * intensity)
volume = 2 + (6 * intensity)
```

---

#### 😠 Anger

* Slightly faster
* Sharper tone
* High volume

```
speed = 1.0 + (0.2 * intensity)
pitch = -0.1 + (0.2 * intensity)
volume = 4 + (6 * intensity)
```

---

#### 😢 Sadness

* Slower speech
* Lower pitch
* Softer volume

```
speed = 1.0 - (0.4 * intensity)
pitch = -0.2 - (0.3 * intensity)
volume = -2 - (4 * intensity)
```

---

#### 😐 Neutral

* No changes
* Default parameters

---

### 5. Audio Processing Pipeline

1. Convert text → speech using **gTTS**
2. Load audio using **pydub**
3. Apply:

   * Speed adjustment
   * Pitch shifting
   * Volume control
4. Export final audio

---

## 🎯 Key Features

* Emotion-aware speech synthesis
* Intensity-based voice modulation
* Real-time audio generation
* Simple web interface
* Fully local setup (no paid APIs required)

---

## 🧪 Example

### Input:

```
"This is the best day ever!!!"
```

### Output:

* Emotion: Joy
* Intensity: High
* Voice: Fast, high-pitched, energetic

---

## 🔮 Future Improvements

* More detailed emotions (surprise, fear, curiosity)
* Transformer-based emotion detection
* Integration with advanced TTS APIs
* Multilingual support
* Real-time streaming

---

## 👨‍💻 Author

**Ashay Tiwari**

---

## 💡 Final Thought

> AI should not just speak — it should *feel*.
