category = input('Enter the category name: ').lower()

match category:
    case "food":
        print("GST rate: 5%")
    case "medicine":
        print("GST Rate: 5%")
    case "apparel":
        print("GST Rate: 12%")
    case "electronics":
        print("GST Rate: 18%")
    case "luxury":
        print("GST Rate: 28%")
    case _:
        print("Invalid category")


