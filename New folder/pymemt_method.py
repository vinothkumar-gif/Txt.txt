# payment_paypal.py
import time
from V_IRCTC import get_connection

def display_train(train):
    """Print train info"""
    print("\n--- Train Details ---")
    print(f"Train ID   : {train['train_id']}")
    print(f"Name       : {train['train_name']}")
    print(f"From       : {train['source']}")
    print(f"To         : {train['destination']}")
    print(f"Start      : {train['start_time']}")
    print(f"Arrival    : {train['arrival_time']}")
    print(f"Fare (per) : ₹{train['fare']:.2f}")
    print("----------------------\n")

def collect_passenger_info():
    """Get passenger booking details"""
    name = input("Passenger Name: ").strip()
    age = int(input("Age: "))
    gender = input("Gender (M/F/O): ").strip().upper()
    num_seats = int(input("Number of Seats: "))
    return {"name": name, "age": age, "gender": gender, "num_seats": num_seats}

def calculate_total(fare, seats):
    """Calculate total fare"""
    return round(float(fare) * seats, 2)

def mock_paypal_payment(email, amount):
    """Mock PayPal payment"""
    if "@" not in email:
        return False, "Invalid PayPal email"
    print(f"Processing PayPal payment for ₹{amount:.2f}...")
    time.sleep(1)
    return True, f"PAYPAL-{int(time.time())}"

def save_booking(train, passenger, total, status, method, txn_ref):
    """Insert booking + payment into DB"""
    try:
        conn = get_connection()
        cur = conn.cursor()

        # Insert booking
        cur.execute("""
            INSERT INTO bookings (train_id, passenger_name, passenger_age, passenger_gender, num_seats, total_amount, payment_status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (train["train_id"], passenger["name"], passenger["age"], passenger["gender"], passenger["num_seats"], total, status))
        booking_id = cur.lastrowid

        # Insert payment
        cur.execute("""
            INSERT INTO payments (booking_id, amount, method, status, txn_reference)
            VALUES (%s, %s, %s, %s, %s)
        """, (booking_id, total, method, status, txn_ref))

        conn.commit()
        cur.close()
        conn.close()
        return booking_id
    except Exception as e:
        print("Error saving booking:", e)
        return None

def paypal_payment_flow(train):
    """
    Main PayPal payment flow
    'train' must be a dictionary with train details fetched earlier.
    """
    display_train(train)

    passenger = collect_passenger_info()
    total_amount = calculate_total(train["fare"], passenger["num_seats"])

    print(f"Total to Pay: ₹{total_amount:.2f}")

    paypal_email = input("Enter PayPal Email: ").strip()
    success, txn_ref = mock_paypal_payment(paypal_email, total_amount)

    if not success:
        print("Payment failed:", txn_ref)
        return

    booking_id = save_booking(train, passenger, total_amount, "SUCCESS", "PayPal", txn_ref)
    if booking_id:
        print("\n✅ Booking Confirmed!")
        print(f"Booking ID: {booking_id}")
        print(f"Transaction Ref: {txn_ref}")
    else:
        print("Booking save failed after payment.")
