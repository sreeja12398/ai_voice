import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text):
  engine=pyttsx3.init()
  engine.setProperty('rate', 150)
  engine.say(text)
  engine.runAndWait()


def speech_to_text():
  recognizer=sr.Recognizer()
  with sr.Microphone() as source:
    print("please speak now in english")
    audio= recognizer.listen(source)

  try: 
    print(" recognizing speech")
    text=recognizer.recognize_google(audio, language="en-US")
    print(f"you said: {text}")
    return text
  except sr.UnknownValueError:
    print("sorry, I didn't understand that")
  except sr.RequestError as e:
    print(f"sorry, there was an error with the speech recognition service; {e}")
  return ""

def translate_text(text, target_language):
  translator=Translator()
  translation=translator.translate(text, dest=target_language)
  print(f"translation text: {translation.text}")
  return translation.text

def display_language_options():
  print("available languages:")
  print("1. Hindi (hi)")
  print("2. Tamil (ta)")
  print("3. Telugu (te)")
  print("4. malayalam (ml)")

  choice= input("Select language (1-4): ")

  language_dict= {
      "1": "hi",
      "2": "ta",
      "3": "te",
      "4": "ml"
  }

  return language_dict.get(choice, "hi")

def main():
  target_language=display_language_options()
  original_text=speech_to_text()

  if original_text:
    translated_text=translate_text(original_text, target_language)

    print("\n speaking original english text:")
    speak(original_text)

    print("\n speaking translated  (display only):")
    speak(translated_text)
  
if __name__ == "__main__":
  main()