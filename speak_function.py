import pyttsx3

# Speak Function

def speak(text):

    engine = pyttsx3.init()

    engine.setProperty("rate",150)
    engine.setProperty("volume",1)

    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    print(text)

    engine.say(text)
    engine.runAndWait()