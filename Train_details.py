import speech_recognition as sr
from connect_mysql import get_connection

def display_trains(rows, not_found_msg="Invalid train details."):
    if not rows:
        print(f"\n{not_found_msg}\n")
        return

    print(f"\n{'Train ID':<10} {'Train Name':<40} {'From':<20} {'To':<20} {'Start':<10} {'Arrival':<10}")
    print("-" * 120)
    for row in rows:
        print(f"{row[0]:<10} {row[1]:<40} {row[2]:<20} {row[3]:<20} {str(row[4]):<10} {str(row[5]):<10}")
    print()

def search_by_pnr(pnr=None):
    if pnr is None:
        pnr = input("Enter PNR (Train ID): ").strip()
    
    if not pnr.isdigit() or len(pnr) != 5:
        print("\nInvalid PNR number. Must be exactly 5 digits.\n")
        return

    conn = get_connection()
    with conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM TrainDetails WHERE train_id = %s", (pnr,))
        display_trains(cursor.fetchall(), not_found_msg="PNR number not found.")

def search_by_name(name=None):
    if name is None:
        name = input("Enter Train Name: ").strip()
    if not name:
        print("\nInvalid train name. Please enter a valid name.\n")
        return
    conn = get_connection()
    with conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM TrainDetails WHERE train_name LIKE %s", (f"%{name}%",))
        display_trains(cursor.fetchall(), not_found_msg="Invalid train details.")

def search_by_route(source=None, dest=None):
    if source is None:
        source = input("Enter Source Station: ").strip()
    if dest is None:
        dest = input("Enter Destination Station: ").strip()

    if not source or not dest:
        print("\nPlease enter both source and destination stations.\n")
        return

    conn = get_connection()
    with conn:
        cursor = conn.cursor()
        query = """
            SELECT * FROM TrainDetails
            WHERE source_station LIKE %s AND destination_station LIKE %s
        """
        cursor.execute(query, (f"%{source}%", f"%{dest}%"))
        display_trains(cursor.fetchall(), not_found_msg="No trains found for the given route.")

def show_all_trains():
    conn = get_connection()
    with conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM TrainDetails ORDER BY train_name")
        display_trains(cursor.fetchall(), not_found_msg="No trains available.")

# --- Voice recognition function ---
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

    # Basic intent parsing based on keywords
    if "pnr" in query:
        # Extract digits from query as PNR
        import re
        pnr_numbers = re.findall(r'\d+', query)
        if pnr_numbers:
            search_by_pnr(pnr_numbers[0])
        else:
            print("No PNR number detected in your voice input.")
    elif "from" in query and "to" in query:
        # Extract source and destination words (simple heuristic)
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
        # Treat whole query as train name
        search_by_name(query)

def main():
    print("=== Train Search System ===")
    while True:
        print("\nTrain Search Menu:")
        print("1. Search by PNR (Train ID)")
        print("2. Search by Train Name")
        print("3. Search by Source and Destination (Route)")
        print("4. Voice Search")
        print("5. Show All Trains")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            search_by_pnr()
        elif choice == '2':
            search_by_name()
        elif choice == '3':
            search_by_route()
        elif choice == '4':
            voice_search()
        elif choice == '5':
            show_all_trains()
        elif choice == '6':
            print("Exiting Train Search. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
