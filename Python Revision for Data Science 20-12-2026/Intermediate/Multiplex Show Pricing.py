show_slot = input("Enter your show slot: ").lower()

match show_slot:
    case "morning":
        print("Ticket: 150")
    case "afternoon":
        print("Ticket: 200")
    case "evening":
        print("Ticket: 300")
    case "night":
        print("Ticket: 250")
    case _:
        print("Invalid show slot")