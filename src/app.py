# Holiday Planner App
APP_NAME = "Holiday Planner"
VERSION  = "1.0.0"

def greet(user):
    print(f"Welcome, {user}!")

if __name__ == "__main__":
    greet("Guest")

def list_destinations():
    destinations = ["Paris", "Tokyo", "Bali", "New York"]
    for d in destinations:
        print(f"  - {d}")
