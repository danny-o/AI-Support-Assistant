
def main():
    print("AI Support Assistant")
    print("____________________")

    while True:
        message = input("\nCustomer: ")

        if message == "exit":
            break
        print(f'\nReceived message: {message}')

if __name__ == "__main__":
    main()