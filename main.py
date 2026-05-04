import speech_recognition as sr
import webbrowser
import pyttsx4 
import yt_dlp
import sys

engine = pyttsx4.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def playSong(query):
   
    ydl_opts = {
        'quiet': True,
        'skip_download': True,
        'extract_flat': True,  
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{query}", download=False)
        if 'entries' in info and len(info['entries']) > 0:
            first_video = info['entries'][0]
            url = f"https://www.youtube.com/watch?v={first_video['id']}"
            speak(f"Playing {query}")
            webbrowser.open(url)
        else:
            speak("Sorry, I couldn't find that song.")

def processCommand(c):
    # Convert command to lowercase once to make things easier
    c = c.lower()
    
    if "open google" in c:
        speak("opening google")
        webbrowser.open("https://google.com")
    elif "open facebook" in c:
        speak("opening Facebook")
        webbrowser.open("https://fb.com")
    elif "open instagram" in c:
        speak("opening instagram")
        webbrowser.open("https://www.instagram.com/")
    elif "open youtube" in c:
        speak("opening Youtube")
        webbrowser.open("https://youtube.com")
    elif c.startswith("play"):
        # Extracts the song name by taking everything after the word "play"
        query = " ".join(c.split()[1:])
        playSong(query)
    elif "stop" in c or "exit" in c:
        speak("Goodbye!")
        sys.exit()

if __name__ == "__main__":
    speak("Initializing jarvis...")
    
    # Initialize recognizer outside the loop to save memory
    r = sr.Recognizer()

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word 'Jarvis'...")
                # Adjust for background noise quickly
                r.adjust_for_ambient_noise(source, duration=0.5) 
                audio = r.listen(source, timeout=3, phrase_time_limit=2)
            
            # Recognize speech
            word = r.recognize_google(audio)
            print(f"Heard: {word}")
            
            if word.lower() == "jarvis":
                speak("HMMM")
                
                with sr.Microphone() as source:
                    print("Jarvis Active.... Waiting for command...")
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    # Added timeouts here so it doesn't freeze waiting for a command
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                    
                command = r.recognize_google(audio)
                print(f"Command received: {command}")
                processCommand(command)

        # Silently ignore when the microphone doesn't hear a recognized word
        except sr.UnknownValueError:
            pass 
        # Silently ignore when no one speaks during the timeout period
        except sr.WaitTimeoutError:
            pass
        # Print actual errors (like no internet connection)
        except Exception as e:
            print("Error: {0}".format(e))