alphabet = "abcdefghijklmnopqrstuvwxyz"

def caesar(start_text, shift_amount, direction):
    result = ""

    if direction == "decode":
        shift_amount *= -1

    for letter in start_text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position + shift_amount) % 26
            result += alphabet[new_position]
        else:
            result += letter

    print(f"Your {direction}d message is: {result}")


should_continue = True

while should_continue:
    direction = input("Type 'encode' to encrypt, or 'decode' to decrypt:\n").lower()

    text = input("Type your message:\n").lower()

    shift = int(input("Type the shift number:\n"))

    caesar(text, shift, direction)

    restart = input("Type 'yes' to continue or 'no' to exit:\n").lower()

    if restart == "no":
        should_continue = False
        print("Goodbye!")
