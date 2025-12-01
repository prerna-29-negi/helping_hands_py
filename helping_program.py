from datetime import datetime
import mysql.connector
from mysql.connector import Error
from decimal import Decimal

# --- MySQL Database Connection ---
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="pythonpython",
        database="helping_program"
    )
    if conn.is_connected():
        print(" Connected to MySQL database!")
    cursor = conn.cursor()
except Error as e:
    print(f"MySQL Connection Error: {e}")
    conn = None
    cursor = None


def make_donation(ngo_name):
    while True:
        print(f"\nYou chose to donate to {ngo_name}")
        print("Select your donation method:")
        print("1. Bank Account")
        print("2. Phone Number")
        print("3. Google Pay / UPI")
        print("4. QR Code")
        print("5. Cancel Donation")

        method_choice = input("Enter your choice (1-5): ")

        if method_choice == "5":
            print("Donation cancelled.")
            return

        if method_choice not in ["1", "2", "3", "4"]:
            print("Invalid choice, please try again.")
            continue

        

        if method_choice == "1":
            print("\n BANK ACCOUNT DONATION SELECTED")

            sender_acc = input("Enter Sender's Account Number: ")
            receiver_acc = input("Enter Receiver's Account Number: ")
            sender_name = input("Enter Sender's Name: ")
            receiver_name = input("Enter Receiver's Name: ")

            print("\nDetails Received:")
            print(f"• Sender Account Number: {sender_acc}")
            print(f"• Receiver Account Number: {receiver_acc}")
            print(f"• Sender Name: {sender_name}")
            print(f"• Receiver Name: {receiver_name}")

            method_text = f"Bank (Sender: {sender_acc}, Receiver: {receiver_acc})"

        elif method_choice == "2":
            print("\n PHONE NUMBER DONATION SELECTED")
            phone = input("Enter Phone Number: ")
            method_text = f"Phone ({phone})"

        elif method_choice == "3":
            print("\n UPI DONATION SELECTED")
            upi_id = input("Enter UPI ID (example: name@upi): ")
            method_text = f"UPI ({upi_id})"

        elif method_choice == "4":
            print("\n QR CODE DONATION SELECTED")
            print("Please scan the QR code to proceed.")
            method_text = "QR Code"

        
        amount = input("\nEnter donation amount (in ₹): ").replace(",", "")

        try:
            amount_decimal = Decimal(amount)
            if amount_decimal <= 0:
                raise ValueError
        except:
            print("Please enter a valid positive amount.")
            continue

        formatted_amount = f"{amount_decimal:,.2f}"
        print(f"\n Donation of ₹{formatted_amount} sent to {ngo_name} via {method_text}.")
        print(" Thank you for your contribution!")

        
        if cursor:
            try:
                sql = "INSERT INTO donations (ngo_name, amount, method, donation_date) VALUES (%s, %s, %s, NOW())"
                values = (ngo_name, float(amount_decimal), method_text)
                cursor.execute(sql, values)
                conn.commit()
                print(" Donation recorded in the database!")
            except Exception as e:
                print(f" Could not record donation: {e}")

        return


def schedule_visit(ngo_name):
    while True:
        date_str = input(f"\nEnter preferred visit date for {ngo_name} (YYYY-MM-DD) or type 'cancel': ")

        if date_str.lower() == "cancel":
            print("Visit scheduling cancelled.")
            return

        try:
            visit_date = datetime.strptime(date_str, "%Y-%m-%d")
            if visit_date.date() < datetime.today().date():
                print("Date must be in the future. Try again.")
                continue

            print(f"Appointment scheduled with {ngo_name} on {visit_date.strftime('%Y-%m-%d')}.")

            if cursor:
                try:
                    sql = "INSERT INTO visits (ngo_name, visit_date, scheduled_on) VALUES (%s, %s, NOW())"
                    values = (ngo_name, visit_date.strftime("%Y-%m-%d"))
                    cursor.execute(sql, values)
                    conn.commit()
                    print("💾 Visit recorded in the database!")
                except Exception as e:
                    print(f" Could not record visit: {e}")

            return

        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")


def main():
    print(" Welcome to the Helping Program!")
    input("Press Enter to continue...")

    districts = [
        "Almora", "Bageshwar", "Chamoli", "Champawat", "Dehradun",
        "Haridwar", "Nainital", "Pauri Garhwal", "Pithoragarh",
        "Rudraprayag", "Tehri Garhwal", "Udham Singh Nagar", "Uttarkashi"
    ]

    
    ngos_data = {
        "Disabled People": {
            "Almora": [{"name": "Almora Ability Foundation", "address": "Mall Road, Almora", "phone": "9876501111", "email": "almoraability@example.com"}],
            "Bageshwar": [{"name": "Bageshwar Helping Hands", "address": "Kapkot, Bageshwar", "phone": "9123456780", "email": "bageshwarhelp@example.com"}],
            "Chamoli": [{"name": "Chamoli Disability Care", "address": "Gopeshwar, Chamoli", "phone": "9345678901", "email": "chamolidisability@example.com"}],
            "Champawat": [{"name": "Champawat Support NGO", "address": "Lohaghat, Champawat", "phone": "9234567810", "email": "champawatsupport@example.com"}],
            "Dehradun": [{"name": "Helping Hands NGO", "address": "Rajpur Road, Dehradun", "phone": "9876543210", "email": "helpinghands@example.com"}],
            "Haridwar": [{"name": "Care Foundation", "address": "Shivalik Nagar, Haridwar", "phone": "9012345678", "email": "carefoundation@example.com"}],
            "Nainital": [{"name": "Nainital Hope Trust", "address": "Tallital, Nainital", "phone": "9988776655", "email": "nainitalhope@example.com"}],
            "Pauri Garhwal": [{"name": "Udaan Trust", "address": "Srinagar, Pauri Garhwal", "phone": "8800112233", "email": "udaantrust@example.com"}],
            "Pithoragarh": [{"name": "Pithoragarh Disability Help", "address": "Dharchula, Pithoragarh", "phone": "9122334455", "email": "pithorhelp@example.com"}],
            "Rudraprayag": [{"name": "Rudra Ability Centre", "address": "Rudraprayag Town", "phone": "9667788990", "email": "rudraability@example.com"}],
            "Tehri Garhwal": [{"name": "Tehri Disabled Care", "address": "New Tehri", "phone": "9344556677", "email": "tehricare@example.com"}],
            "Udham Singh Nagar": [{"name": "US Nagar Disability Trust", "address": "Rudrapur", "phone": "9555111222", "email": "usnagartrust@example.com"}],
            "Uttarkashi": [{"name": "Uttarkashi Disability Centre", "address": "Uttarkashi Town", "phone": "9445566778", "email": "uttarkashicare@example.com"}]
        },
        "Widow Woman": {
            "Almora": [{"name": "Women Care NGO", "address": "Mall Road, Almora", "phone": "9876501234", "email": "womencare@example.com"}],
            "Bageshwar": [{"name": "Bageshwar Women Welfare", "address": "Garur, Bageshwar", "phone": "9345678123", "email": "bageshwarwomen@example.com"}],
            "Chamoli": [{"name": "Chamoli Women Support", "address": "Joshimath, Chamoli", "phone": "9786543210", "email": "chamoliwomen@example.com"}],
            "Champawat": [{"name": "Champawat Women Trust", "address": "Champawat Town", "phone": "9234567891", "email": "champawatwomen@example.com"}],
            "Dehradun": [{"name": "Sakhi Foundation", "address": "Rajpur Road, Dehradun", "phone": "9811122233", "email": "sakhi@example.com"}],
            "Haridwar": [{"name": "Haridwar Widow Support", "address": "Jwalapur, Haridwar", "phone": "9080706050", "email": "haridwarwidow@example.com"}],
            "Nainital": [{"name": "Nainital Women Trust", "address": "Mallital, Nainital", "phone": "9455667788", "email": "nainitalwomen@example.com"}],
            "Pauri Garhwal": [{"name": "Pauri Widow NGO", "address": "Kotdwar, Pauri Garhwal", "phone": "9344556677", "email": "pauriwidow@example.com"}],
            "Pithoragarh": [{"name": "Pithoragarh Widow Support", "address": "Didihat, Pithoragarh", "phone": "9334455667", "email": "pithorwidow@example.com"}],
            "Rudraprayag": [{"name": "Rudraprayag Widow Care", "address": "Guptkashi, Rudraprayag", "phone": "9771122334", "email": "rudrawidow@example.com"}],
            "Tehri Garhwal": [{"name": "Tehri Widow Welfare", "address": "Chamba, Tehri Garhwal", "phone": "9667788991", "email": "tehriwidow@example.com"}],
            "Udham Singh Nagar": [{"name": "US Nagar Widow Support", "address": "Kashipur", "phone": "9555333444", "email": "usnagarwidow@example.com"}],
            "Uttarkashi": [{"name": "Uttarkashi Widow Trust", "address": "Gangotri Road, Uttarkashi", "phone": "9445566788", "email": "uttarkashiwidow@example.com"}]
        },
        "Orphan Child": {
            "Almora": [{"name": "Almora Orphan Home", "address": "Almora Bazaar", "phone": "9888111222", "email": "almoraorphan@example.com"}],
            "Bageshwar": [{"name": "Bageshwar Orphan Care", "address": "Bageshwar Town", "phone": "9776655443", "email": "bageshwarorphan@example.com"}],
            "Chamoli": [{"name": "Chamoli Orphan Trust", "address": "Karnaprayag, Chamoli", "phone": "9333444555", "email": "chamoliorphan@example.com"}],
            "Champawat": [{"name": "Champawat Orphan Centre", "address": "Tanakpur, Champawat", "phone": "9555998877", "email": "champawatorphan@example.com"}],
            "Dehradun": [{"name": "Care for Kids NGO", "address": "Balliwala, Dehradun", "phone": "9777334455", "email": "carekids@example.com"}],
            "Haridwar": [{"name": "Haridwar Orphanage", "address": "Kankhal, Haridwar", "phone": "9445566779", "email": "haridwarorphan@example.com"}],
            "Nainital": [{"name": "Nainital Orphan Support", "address": "Bhowali, Nainital", "phone": "9333445566", "email": "nainitalorphan@example.com"}],
            "Pauri Garhwal": [{"name": "Pauri Orphan Trust", "address": "Devprayag, Pauri Garhwal", "phone": "9667788992", "email": "pauriorphan@example.com"}],
            "Pithoragarh": [{"name": "Pithoragarh Orphan Home", "address": "Berinag, Pithoragarh", "phone": "9334455778", "email": "pithororphan@example.com"}],
            "Rudraprayag": [{"name": "Rudraprayag Orphan NGO", "address": "Ukhimath, Rudraprayag", "phone": "9555443322", "email": "rudraorphan@example.com"}],
            "Tehri Garhwal": [{"name": "Tehri Orphan Centre", "address": "Narendranagar, Tehri", "phone": "9667788993", "email": "tehrioorphan@example.com"}],
            "Udham Singh Nagar": [{"name": "Smile Foundation", "address": "Rudrapur, US Nagar", "phone": "9555111222", "email": "smile@example.com"}],
            "Uttarkashi": [{"name": "Uttarkashi Orphan Trust", "address": "Maneri, Uttarkashi", "phone": "9333445599", "email": "uttarkashiorphan@example.com"}]
        }
    }

    
    while True:
        print("\nAvailable districts in Uttarakhand:")
        print(", ".join(districts))

        district = input("\nEnter the district where you want to help (or type 'exit' to quit): ").strip().title()

        if district.lower() == "exit":
            print("\nThank you for using the Helping Program. Goodbye!")
            break

        if district not in districts:
            print("\nInvalid district. Please try again.")
            continue

        print(f"\nYou selected district: {district}")
        print("Whom do you want to help?")
        print("1. Disabled People")
        print("2. Widow Woman")
        print("3. Orphan Child")
        print("4. Exit")

        choice = input("Enter your choice (1/2/3/4): ")

        if choice == "4":
            print("\nThank you for using the Helping Program. Goodbye!")
            break

        if choice == "1":
            category = "Disabled People"
        elif choice == "2":
            category = "Widow Woman"
        elif choice == "3":
            category = "Orphan Child"
        else:
            print("\nInvalid choice, please try again.")
            continue

        ngos = ngos_data.get(category, {}).get(district, [])

        if not ngos:
            print(f"\nSorry, no NGOs found in {district} for {category}.")
            continue

        print(f"\nYou chose: {category} in {district}")
        print("Here are the NGOs available:")

        for i, ngo in enumerate(ngos, 1):
            print(f"{i}. {ngo['name']}")

        ngo_choice = input("\nEnter the NGO number you want to know more about: ")

        if ngo_choice.isdigit() and 1 <= int(ngo_choice) <= len(ngos):
            selected_ngo = ngos[int(ngo_choice) - 1]

            print(f"\n You selected: {selected_ngo['name']}")
            print("-" * 40)
            print(f" Address: {selected_ngo['address']}")
            print(f" Phone: {selected_ngo['phone']}")
            print(f"  Email: {selected_ngo['email']}")
            print("-" * 40)

            while True:
                print("\nWhat would you like to do next?")
                print("1. Donate")
                print("2. Schedule a Visit")
                print("3. Go Back / Main Menu")

                action = input("Enter your choice: ")

                if action == "1":
                    make_donation(selected_ngo['name'])
                elif action == "2":
                    schedule_visit(selected_ngo['name'])
                elif action == "3":
                    print("Returning to main menu...")
                    break
                else:
                    print("Invalid option. Try again.")

        else:
            print("\nInvalid NGO choice. Please try again.")

    if conn:
        cursor.close()
        conn.close()
        print(" MySQL connection closed.")



if __name__ == "__main__":
    main()
    import mysql.connector