import hashlib
import datetime

class UserProfile:
    def __init__(self, user_id, email, username):
        self.user_id = user_id
        self.email = email
        self.username = username
        self.location = None
        self.marketing_consent = False
        self.activity_tracking_consent = False
        # Essential data collected by default for service operation
        self.creation_date = datetime.datetime.now()

    def set_location(self, location, consent=False):
        # Illustrates explicit consent for non-essential data
        if consent:
            self.location = location
            print(f"User {self.username}: Location '{location}' set with explicit consent.")
        else:
            print(f"User {self.username}: Location not set. Explicit consent required (privacy by default).")

    def grant_marketing_consent(self):
        self.marketing_consent = True
        print(f"User {self.username}: Marketing consent granted.")

    def revoke_marketing_consent(self):
        self.marketing_consent = False
        print(f"User {self.username}: Marketing consent revoked.")

    def grant_activity_tracking_consent(self):
        self.activity_tracking_consent = True
        print(f"User {self.username}: Activity tracking consent granted.")

    def __str__(self):
        return (f"User ID: {self.user_id}, Username: {self.username}, Email: {self.email}\n"
                f"  Location: {self.location if self.location else 'Not provided (privacy by default)'}\n"
                f"  Marketing Consent: {self.marketing_consent}\n"
                f"  Activity Tracking: {self.activity_tracking_consent}")

class DigitalService:
    def __init__(self):
        self.users = {}
        self.activity_logs = []
        print("Digital Service initialized. Privacy by default is the guiding principle.")

    def register_user(self, email, username):
        # Pseudonymized ID for internal use, protecting direct email exposure
        user_id = hashlib.sha256(email.encode()).hexdigest()[:10]
        if user_id in self.users:
            print(f"Error: User with email {email} already exists.")
            return None
        
        # Essential data collection for service functionality (e.g., login)
        user = UserProfile(user_id, email, username)
        self.users[user_id] = user
        print(f"User '{username}' registered with ID '{user_id}'. Essential data collected.")
        return user

    def record_activity(self, user_id, action, ip_address):
        user = self.users.get(user_id)
        if not user:
            print(f"Error: User ID {user_id} not found.")
            return

        # Privacy by default: Only record activity if consent is given
        if user.activity_tracking_consent:
            # Anonymize IP address for logs to protect user privacy
            anonymized_ip = hashlib.sha256(ip_address.encode()).hexdigest()[:12]
            log_entry = {
                "timestamp": datetime.datetime.now().isoformat(),
                "user_id": user_id, # Pseudonymized user ID
                "action": action,
                "anonymized_ip": anonymized_ip
            }
            self.activity_logs.append(log_entry)
            print(f"Activity recorded for {user.username}: '{action}' (IP anonymized).")
        else:
            print(f"Activity for {user.username} not recorded: Activity tracking consent not granted (privacy by default).")

    def send_marketing_email(self, user_id, message):
        user = self.users.get(user_id)
        if not user:
            print(f"Error: User ID {user_id} not found.")
            return

        # Trust through transparency: Only send marketing if consent is given
        if user.marketing_consent:
            print(f"Sending marketing email to {user.email}: '{message}'")
        else:
            print(f"Marketing email to {user.email} not sent: Marketing consent not granted (privacy by default).")

    def display_user_data(self, user_id):
        user = self.users.get(user_id)
        if user:
            print("\n--- User Profile ---")
            print(user)
            print("--------------------")
        else:
            print(f"User ID {user_id} not found.")

    def display_activity_logs(self):
        print("\n--- Activity Logs (Anonymized) ---")
        if not self.activity_logs:
            print("No activity logs available.")
            return
        for log in self.activity_logs:
            print(f"  {log['timestamp']} | User: {log['user_id']} | Action: {log['action']} | IP: {log['anonymized_ip']}")
        print("----------------------------------")

# --- Simulation --- 
if __name__ == "__main__":
    service = DigitalService()

    # User 1 registers - essential data collected
    user1 = service.register_user("alice@example.com", "Alice")
    if user1:
        # Alice does not provide location consent (privacy by default)
        user1.set_location("New York", consent=False)
        # Alice grants marketing consent
        user1.grant_marketing_consent()
        # Alice grants activity tracking consent
        user1.grant_activity_tracking_consent()

    print("\n--- Alice's initial state ---")
    if user1: service.display_user_data(user1.user_id)

    # User 2 registers - essential data collected
    user2 = service.register_user("bob@example.com", "Bob")
    if user2:
        # Bob provides location consent
        user2.set_location("London", consent=True)
        # Bob does NOT grant marketing consent (privacy by default)
        # Bob does NOT grant activity tracking consent (privacy by default)

    print("\n--- Bob's initial state ---")
    if user2: service.display_user_data(user2.user_id)

    # Simulate activities
    print("\n--- Simulating Activities ---")
    if user1: service.record_activity(user1.user_id, "view_product_page", "192.168.1.100") # Alice has consent
    if user2: service.record_activity(user2.user_id, "add_to_cart", "10.0.0.50") # Bob does not have consent

    # Simulate marketing efforts
    print("\n--- Simulating Marketing ---")
    if user1: service.send_marketing_email(user1.user_id, "Special offer just for you!") # Alice has consent
    if user2: service.send_marketing_email(user2.user_id, "New arrivals you might like!") # Bob does not have consent

    # Display final states and logs
    if user1: service.display_user_data(user1.user_id)
    if user2: service.display_user_data(user2.user_id)
    service.display_activity_logs()
