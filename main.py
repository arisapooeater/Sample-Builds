from functions import *

def main():
    while True:
        print("""
         ________________________________________________
        |                 Country Viewer                 |
        | MENU                                           |
        | 1. Search a country                            |
        | 2. Add country to My Country List              |
        | 3. View My Country List                        |
        | 4. Remove country from My Country List         |
        | 5. Exit                                        |
        |________________________________________________|""")

        choice = input("Choose an option (1/2/3/4/5): ")

        if choice == "1":
            name = input("Enter country name: ")
            for key, value in search_country(name).items():
                print(f"{key}: {value}")
        elif choice == "2":
            name = input("Enter country name to add: ")
            add_country(name)
        elif choice == "3":
            view_mycountrylist()
        elif choice == "4":
            name = input("Enter country name to remove: ")
            remove_country(name)
        elif choice == "5":
            print("Exiting Country Viewer...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()