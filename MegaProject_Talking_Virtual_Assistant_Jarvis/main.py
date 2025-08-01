import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
# from openai import OpenAI



recognizer = sr.Recognizer()
newsapi = "ff74af4b210941068ec66b1ba4101d70"
url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"



def speak(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[2].id)
    engine.say(text)
    engine.runAndWait()
    engine.stop()



def processCommand(c):
    print(c)
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(url)
        if r.status_code == 200:
            # Parse the JSON response
            data = r.json()

            # extract the articles
            articles = data.get('articles', [])[:3]

            # print the headlines
            for article in articles:
                speak(article['title'])
                print(article['title'])
        else:
            print(f"Failed to fetch news: {r.status_code}")
    else:
        # # let OpenAI handle the request
        # client = OpenAI(
        #     api_key = "API_KEY_FROM_OPEN_AI",
        # )
        # completion = client.chat.completions.create(
        #     model = "gpt-3.5-turbo",
        #     messages = [
        #         {"role": "system", "content": "You are a virtual assistant, named Jarvis, skilled in general tasks like Alexa, and Siri"},
        #         {"role": "user", "content":"Help me with account creation in Mindvex website"}
        #     ]
        # )
        # print(completion.choices[0].message.content)
        r = requests.post("http://localhost:11434/api/chat",
            json={
                "model": "mistral",
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant named Jarvis who is great with general tasks like Alexa, and Siri. limit your answers to 100 characters"},
                    {"role": "user", "content": c}
                ]
            }
        )

        output = (r.json()['message']['content'])
        speak(output)


if __name__=="__main__":
    speak("Initializing Jarvis...")
    while True:
        #Listen for the wake word Jarvis
        #obtain audio from the microphone
        r = sr.Recognizer()        
        
        
        #recognize speech using Google
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout = 5, phrase_time_limit = 5)
            word = r.recognize_google(audio)
            if("hello" in word.lower()):
                speak("Yeah")
                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    speak("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)
        except Exception as e:
            print("Error; {0}".format(e))