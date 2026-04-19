def main():
    filename = "message.txt"

    try:
        message = input("Enter a short note/message: ")
        with open(filename, "w") as file:
            file.write(message + "\n")
        print("Message saved!")
        print("\nCurrent file content:")
        with open(filename, "r") as file:
            content = file.read()
            print(content)

        new_note = input("Add another note: ")
        with open(filename, "a") as file:
            file.write(new_note + "\n")
         
        print("\nDisplaying updated content:")
        with open(filename, "r") as file:
            print(file.read())
        
    except FileNotFoundError:
        print(f"Error! The file '{filename}' was not found.")
main()
