# gather inputs 
input_action = input("encrypt or decrypt: ")
input_text = input("Write text: ")
input_shift = int(input("Write shift: "))

# Main function 
def caesar(string, shift, encrypt=True):
    if not isinstance(string, str):
        return "Text must be a string"
    
    if not isinstance(shift, int):
        return "Shift must be an integer"
    
    if  shift < 1 or shift > 25:
        return "Shift must be a number between 1 and 25"
    
    if not encrypt:
        shift = - shift 

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    shifted_alphabet = alphabet[shift:] + alphabet[0:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = string.translate(translation_table)
    return encrypted_text

# encryption and decryption functions
def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
    return caesar(text, shift, False)

# Calling the functions with the input
if input_action == "encrypt":
    print(f'Encrypted text: {encrypt(input_text, input_shift)}')
else:
    print(f'Decrypted text: {decrypt(input_text, input_shift)}')