
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty("rate", 150)

# Speak function
def speak(text):
    print("VAANI:", text)
    engine.say(text)
    engine.runAndWait()

# Listen function
def listen():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)

        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except sr.WaitTimeoutError:
        speak("I did not hear anything.")
        return ""

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        speak("Please check your internet connection.")
        return ""

    except OSError:
        speak("Microphone not detected. Please check your microphone.")
        return ""

# Save notes
def save_note(note):
    with open("my_notes.txt", "a") as file:
        file.write(note + "\n")
    speak("Your note has been saved.")

# Main program
def start_assistant():
    speak("Hello! I am VAANI, your personal voice assistant.")
    speak("How can I help you?")

    while True:
        command = listen()

        if command == "":
            continue

        elif "hello" in command or "hi" in command:
            speak("Hello! Nice to meet you.")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The current time is " + current_time)

        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + today)

        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            speak("Opening Google.")

        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube.")

        elif "search" in command:
            search_text = command.replace("search", "", 1).strip()

            if search_text:
                webbrowser.open(
                    "https://www.google.com/search?q=" + search_text.replace(" ", "+")
                )
                speak("Searching Google for " + search_text)
            else:
                speak("Please say what you want to search.")

        elif "remember" in command or "save note" in command:
            note = command.replace("remember", "", 1)
            note = note.replace("save note", "", 1).strip()

            if note:
                save_note(note)
            else:
                speak("Please say the note you want me to remember.")

        elif "read notes" in command:
            try:
                with open("my_notes.txt", "r") as file:
                    notes = file.read()

                if notes.strip():
                    speak("Here are your saved notes.")
                    speak(notes)
                else:
                    speak("You have no saved notes.")

            except FileNotFoundError:
                speak("You have no saved notes.")

        elif "help" in command:
            speak("You can ask me for time, date, open Google, "
                  "open YouTube, search, remember, or read notes.")

        elif "stop" in command or "exit" in command or "bye" in command:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("Sorry, this command is not available.")

# Run assistant
if __name__ == "__main__":
    start_assistant()
