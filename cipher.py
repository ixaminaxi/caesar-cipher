"""
PL3_Ex7: Caesar Ciphering 
"""

import string
abc = string.ascii_uppercase

def caesar_cipher(message, shift, decode=False):
    """
    Encode or decode a given "message" into its Caesar Cipher
    All messages become uppercase
    Characters not in the alphabet are unchanged
    Negative or > 25 shifts are wrapped
    
    Parameters:
    message: str, the message itself
    shift: int, is how many places the letters move
    decode: bool, True decodes, False (as default) encodes

    Returns: new encoded/decoded (str) message
    """
    # Convert all messages to uppercase, to match alphabet
    message = message.upper()
    # If decode is true, it goes backwards
    if decode:
        shift = -shift
    # Divide shift by alphabet length for remainder
    # to wrap any shift into the alphabet range
    # this will give us a cut point
    wrapped_shift = shift % len(abc)
    # Store the rotated alphabet,
    # with letters from cut point onward, then ones before it
    new_abc = abc[wrapped_shift:] + abc[:wrapped_shift]
    # In mapping, zip pairs the plain abc with shifted abc
    # Dict makes plain abc the key and the shifted abc value
    mapping = (dict(zip(abc, new_abc)))
    result = ''
    for letter in message:
        if letter in mapping:
            result += mapping[letter]
        # If not, add as is (for characters outside the alphabet)
        else:
            result += letter
    return result
