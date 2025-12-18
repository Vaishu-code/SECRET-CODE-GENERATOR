
# Secret Code Generator Using Caesar Cipher
#------------------------------------------

# Function to encode the message
def encode_message(message,shift):
    result=""
    for char in message:

        # Check if character is an uppercase letter
        if char.isupper():
            result +=chr((ord(char)+shift-65)%26+65)

        # Check if character is a lowercase letter
        elif char.islower():
            result +=chr((ord(char)+shift-97)%26+97)

        # If character is not a letter, remain unchanged
        else:
            result +=char
    return result

# Function to decode the message
def decode_message(message,shift):
    return encode_message(message,-shift)

# Function to get user input and perform encoding or decoding

def main():
    while True:
        print("\n..Welcome to the Secret Code Generator!..")
        print("1.Encode a message")
        print("2.Decode a message")
        print("3.Exit")

        choice=input("Enter your choice (1/2/3): ")

        # For encoding a message
        if choice=='1':
            message=input("Enter the message to encode: ")
            
            try:
                shift = int(input("Enter the shift value (1-25): "))
                encoded = encode_message(message,shift)
                print("\nEncoded Message: ", encoded)

            except ValueError:
                print("Invalid shift value! Please enter a number between 1 and 25.")
            
        # For decoding a message
        elif choice=='2':
            message=input("Enter the message to decode: ")

            try:
                shift = int(input("Enter the shift value (1-25): "))
                decoded=decode_message(message,shift)
                print("\nDecoded Message: ",decoded)

            except ValueError:
                print("Invalid shift value! Please enter a number between 1 and 25.")

        # For exiting the program
        elif choice=='3':
            print("Thank you for using the secret code generator! ")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")

    
#Run the main function
if __name__=="__main__":
    main()
                
