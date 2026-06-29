import pyttsx3
import speech_recognition as sr
import eel
import time
#Fairy's speech
def speak(text):
    text = str(text)
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    # Set Zira voice
    engine.setProperty('voice', voices[2].id)
    engine.setProperty('rate', 150)  # Set speech rate
    eel.DisplayMessage(text)
    engine.say(text)
    eel.receiverText(text)
    engine.runAndWait()


def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        eel.DisplayMessage("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, timeout=10, phrase_time_limit=6)

    try:
        print("Recognizing...")
        eel.DisplayMessage("Recognizing...")
        query = r.recognize_google(audio, language='en-us')
        print(f"User said: {query}")
        eel.DisplayMessage(query)
        time.sleep(2)
        #speak(query)
        #eel.ShowHood()
    except Exception as e:
        print("Say that again please...")
        eel.DisplayMessage("Say that again please...")
        return ""
    return query.lower()

@eel.expose
def allCommands(message=1):
    if message == 1:
        query = takecommand()
        eel.senderText(query)
    else:
        query = message
        eel.senderText(query)

    try:
     query= takecommand()
     print(query)

     if "open" in query:
      from engine.features import openCommand
      openCommand(query)
     elif "on youtube" in query:
        from engine.features import PlayYoutube
        PlayYoutube(query)
    # message block
     elif "send message" in query or "phone call" in query or "video call" in query:
         import engine.features 
         message = ""
         contact_no, name = engine.features.findContact(query)
         if contact_no != 0:
             if "send message" in query:
                 message = 'message'
                 speak("what message to send")
                 query = takecommand()
             elif "phone call" in query:
                 message = 'call'
             else:
                 message = 'video call'
             engine.features.whatsApp(contact_no, query, message, name)

     else:
        from engine.features import chatBot
        chatBot(query)
    except:
        print("something went wrong")
    eel.ShowHood()