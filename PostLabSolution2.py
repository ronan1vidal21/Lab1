def main():
    filename = input("Enter the filename: ")
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
        lines = [line.rstrip("\n") for line in lines]
        while True:
            print(f"\nThe file has {len(lines)} lines.")
            try:
                choice = int(input("Enter a line number (0 to quit): "))
            except ValueError:
                print("Please enter a valid integer.")
                continue
            if choice == 0:
                print("Exiting program.")
                break
            elif 1 <= choice <= len(lines):
                print(f"Line {choice}: {lines[choice - 1]}")
            else:
                print("Invalid line number. Try again.")
    except FileNotFoundError:
        print("File not found. Please check the filename and try again.")

if __name__ == "__main__":
    main()
