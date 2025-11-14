import streamlit as st #for building the web interface
import speech_recognition as sr #for recognizing and transcribing spoken words


# --------------------------------------------------------------
# Function to capture and transcribe the user's speech
# --------------------------------------------------------------
def transcribe_speech():
    # Initialize recognizer class
    r = sr.Recognizer() # creates an object that can process audio
    
    # Reading Microphone as source
    with sr.Microphone() as source: #accesses the computer’s microphone
        st.info("🎤 Speak now...")

        r.adjust_for_ambient_noise(source, duration=0.5)  # better accuracy in noisy environments
        # listen for speech and store in audio_text variable
        audio_text = r.listen(source) #captures what we say
        st.info("📝Transcribing...")

        try:
            # using Google Speech Recognition
            text = r.recognize_google(audio_text) #sends the audio to Google’s free API for transcription
            return text
        
        # Error raised when speech is not understandable
        except sr.UnknownValueError:
            return "❌ Could not understand audio."
        
         # Error raised when the API request fails (no internet, blocked, etc.)
        except sr.RequestError:
            return "⚠️ Could not connect to the recognition service."
        
        # Catch any other unexpected error
        except Exception as e:
            return f"⚠️ Error: {e}"



# --------------------------------------------------------------
# Main Streamlit application
# --------------------------------------------------------------
def main():
    st.set_page_config(page_title="Speech Recognition App", page_icon="🎙️")
    st.title(" 🎙️ Speech Recognition App") 
    st.write("Click the button below and start speaking. Your voice will be converted to text.") #displays instructions and results

    # add a button to trigger speech recognition
    if st.button("Start Recording 🎤", type="primary"): # # "type='primary'" gives it a highlighted style
        
        # Display loading animation while listening
        with st.spinner("Listening..."):
            text = transcribe_speech()

        st.success("Transcription completed!") ## Inform the user that transcription is done
        # Display the transcribed text
        st.write("### 📝 Your Text:")
        st.write(text)

    # Horizontal separator for UI structure
    st.divider()
    # Footer text
    st.caption("Powered by Google Speech Recognition API")

# --------------------------------------------------------------
# Run the app
# --------------------------------------------------------------
if __name__ == "__main__":
    main()
