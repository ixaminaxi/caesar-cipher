"""
Runs the function from cipher.py
Asks the user message and shift
Output is encoded and decoded messages
"""
from cipher import caesar_cipher
message = input('Enter a message: ')
shift = int(input('Enter a shift: '))
encoded_message = caesar_cipher(message, shift)
decoded_message = caesar_cipher(encoded_message, shift, decode=True)
print("Encoded:", encoded_message)
print("Decoded:", decoded_message)
