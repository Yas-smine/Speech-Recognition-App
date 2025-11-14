# 🎙️ Speech Recognition App

This is a Python web application that converts spoken words into text in real-time using **Streamlit** for the interface and **Google Speech Recognition API** for transcription.

---

## How It Works

1. **Microphone Access:**  
   The app uses the `speech_recognition` library to access the computer’s microphone.

2. **Noise Adjustment:**  
   Before listening, it automatically adjusts for background noise (`recognizer.adjust_for_ambient_noise`) to improve transcription accuracy.

3. **Audio Capture:**  
   When the user clicks the **Start Recording** button, the app listens to the microphone input and stores it as an audio object.

4. **Speech-to-Text Conversion:**  
   The captured audio is sent to **Google’s free Speech Recognition API** via `recognizer.recognize_google(audio)` which returns the transcribed text.

5. **Error Handling:**  
   The app handles common errors, including:
   - `UnknownValueError`: When speech cannot be understood.
   - `RequestError`: When there is a problem connecting to the Google API.
   - Other unexpected errors.

6. **Display Results:**  
   The transcribed text is displayed in the Streamlit interface, along with helpful messages while recording and processing.

---

## Features

- Real-time voice transcription
- Microphone input with background noise adjustment
- Clear, user-friendly interface with Streamlit
- Error handling for network and recognition issues
- Simple deployment on any computer with Python

---
