import speech_recognition as sr

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak something...")
    recognizer.adjust_for_ambient_noise(source)

    audio = recognizer.listen(source)

try:
    text = recognizer.recognize_google(audio)

    print("\nYou said:")
    print(text)

    with open("output.txt", "w", encoding="utf-8") as file:
        file.write(text)

    print("\nSaved in output.txt")

except sr.UnknownValueError:
    print("Sorry, could not understand.")

except sr.RequestError:
    print("Internet connection required.")