import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import requests
import random
import math
import subprocess
import wikipedia

# ==================== TEXT-TO-SPEECH (RELIABLE FIX FOR WINDOWS) ====================
def speak(text):
    """Creates a fresh engine each time - guarantees voice output every response"""
    print(f"Alexis: {text}")
    
    engine = pyttsx3.init("sapi5")  # New engine every time = no silent issues
    
    # Choose Zira (female voice) if available, else fallback
    voices = engine.getProperty("voices")
    preferred_voice = voices[0].id
    for voice in voices:
        if "zira" in voice.name.lower():
            preferred_voice = voice.id
            break
    
    engine.setProperty("voice", preferred_voice)
    engine.setProperty("rate", 180)   # Natural speed
    engine.setProperty("volume", 1.0) # Full volume
    
    engine.say(text)
    engine.runAndWait()
    engine.stop()  # Clean up

# ==================== SPEECH RECOGNITION ====================
def get_audio():
    r = sr.Recognizer()
    mic_index = 2  # Your working mic index (change if needed after testing)

    with sr.Microphone(device_index=mic_index) as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=6, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            speak("I didn't hear anything. Please try again.")
            return ""

    try:
        text = r.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't understand that.")
        return ""
    except sr.RequestError:
        speak("No internet connection for speech recognition.")
        return ""
    except Exception:
        speak("Something went wrong while listening.")
        return ""

# ==================== FEATURES ====================
def get_weather(city="Delhi"):
    API_KEY = "614fd847cd2423dc7e46561f122c8fd2"  # Your working API key inserted!
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        data = requests.get(url).json()
        if data.get("cod") == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            city_name = data["name"]
            return f"The weather in {city_name} is {desc} with {temp} degrees Celsius."
        else:
            return "Sorry, I couldn't find that city."
    except:
        return "Weather service is unavailable right now."

def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Algorithm: A word used by programmers when they don't want to explain what they did.",
        "How many programmers does it take to change a light bulb? None — that's a hardware problem.",
        "Why did the computer go to therapy? It had too many bytes of emotional baggage!",
        "I'm reading a book on anti-gravity. It's impossible to put down!"
    ]
    return random.choice(jokes)

def calculate(expression):
    safe_dict = {"math": math, "__builtins__": {}}
    try:
        result = eval(expression, safe_dict)
        return f"The result is {result}"
    except:
        return "Sorry, I couldn't calculate that."

def open_app(app_name):
    apps = {
        "calculator": "calc",
        "notepad": "notepad",
        "paint": "mspaint",
        "task manager": "taskmgr",
        "command prompt": "cmd",
        "chrome": "chrome",
        "edge": "msedge"
    }
    app = app_name.lower()
    if app in apps:
        subprocess.Popen(apps[app])
        return f"Opening {app_name}"
    return "I don't know how to open that app yet."

# ==================== GREETING ====================
speak("Hello! I'm Alexis 2.0, your fully upgraded voice assistant. I can tell time, weather, jokes, do math, open apps, search the web, and more!")

# ==================== MAIN LOOP ====================
while True:
    command = get_audio()
    if not command:
        continue

    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you today?")

    elif "name" in command:
        speak("My name is Alexis 2.0, your personal voice assistant.")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    elif "date" in command or "today" in command:
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {current_date}")

    elif "weather" in command:
        # Better way: split the command and extract city name
        parts = command.replace("weather", "").replace("in", "").replace("the", "").split()
        city = " ".join(parts).strip()
        if not city:
            city = "Delhi"
        weather_info = get_weather(city)
        speak(weather_info)

    elif "joke" in command:
        joke = tell_joke()
        speak(joke)

    elif "calculate" in command or "math" in command:
        expr = command.replace("calculate", "").replace("math", "").strip()
        if expr:
            result = calculate(expr)
            speak(result)
        else:
            speak("What would you like me to calculate?")

    elif "open" in command:
        app = command.replace("open", "").strip()
        if app:
            response = open_app(app)
            speak(response)
        else:
            speak("What app would you like me to open?")

    elif "search" in command:
        query = command.replace("search", "").replace("for", "").strip()
        if query:
            speak(f"Searching for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            speak("What do you want to search for?")

    elif "youtube" in command or "play" in command:
        query = command.replace("play", "").replace("on youtube", "").replace("youtube", "").strip()
        if query:
            speak(f"Opening YouTube to play {query}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}")
        else:
            speak("What do you want to watch on YouTube?")

    elif any(x in command for x in ["who is", "what is", "wikipedia", "tell me about"]):
        topic = command.replace("who is", "").replace("what is", "").replace("wikipedia", "").replace("tell me about", "").strip()
        if topic:
            try:
                summary = wikipedia.summary(topic, sentences=2)
                speak(summary)
            except:
                speak("I couldn't find information about that.")
        else:
            speak("Who or what would you like to know about?")

    elif any(word in command for word in ["bye", "exit", "quit", "stop", "goodbye"]):
        speak("Goodbye! Have a wonderful day.")
        break

    else:
        speak("I don't understand that command yet. You can ask for time, weather, jokes, math, apps, search, or YouTube.")