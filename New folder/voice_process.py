
import re
from Train_details import search_by_pnr, search_by_name, search_by_route

def get_voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please say your search query...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError:
        print("Could not request results from the speech service.")
    return None

def voice_search():
    query = get_voice_input()
    if not query:
        return

    # Basic intent parsing
    if "pnr" in query:
        pnr_numbers = re.findall(r'\d+', query)
        if pnr_numbers:
            search_by_pnr(pnr_numbers[0])
        else:
            print("No PNR number detected in your voice input.")
    elif "from" in query and "to" in query:
        parts = query.split()
        try:
            from_index = parts.index("from")
            to_index = parts.index("to")
            source = parts[from_index + 1]
            dest = parts[to_index + 1]
            search_by_route(source, dest)
        except (ValueError, IndexError):
            print("Could not parse source and destination from your voice input.")
    else:
        search_by_name(query)