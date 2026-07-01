import speech_recognition as sr

def listen():

    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 1
    recognizer.energy_threshold = 300

    try:
        with sr.Microphone() as source:
            print("\n Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=2)

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

        text = recognizer.recognize_google(audio)
        print(f"You: {text}")
        return text

    except sr.WaitTimeoutError:
        print(" No speech detected. Please try again.")
        return None

    except sr.UnknownValueError:
        print(" Sorry, I couldn't understand you.")
        return None

    except sr.RequestError as e:
        print(f"Speech Recognition Error: {e}")
        return None