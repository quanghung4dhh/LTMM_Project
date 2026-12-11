
def show_main_menu() -> None:
    """Display the main menu."""
    print("\n" + "=" * 50)
    print("          CRYPTOGRAPHY TOOLKIT")
    print("=" * 50)
    print("1. Substitution Ciphers")
    print("2. Transposition Ciphers")
    print("3. Modern Ciphers (DES / AES)")
    print("4. Cryptanalysis")
    print("5. Exit")
    print("=" * 50)


def main() -> None:
    """Main program loop."""
    while True:
        show_main_menu()

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            print("\nSubstitution Ciphers - Coming next.")
        elif choice == "2":
            print("\nTransposition Ciphers - Coming next.")
        elif choice == "3":
            print("\nModern Ciphers - Coming next.")
        elif choice == "4":
            print("\nCryptanalysis - Coming next.")
        elif choice == "5":
            print("\nExiting Cryptography Toolkit. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
