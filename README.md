# Caesar Cipher

A Python module that encodes and decodes text with a Caesar cipher, plus a small script to try it. Built with the standard library only.

## What it does
`caesar_cipher(message, shift, decode=False)` shifts every letter of a message along the alphabet. Spaces and punctuation are left unchanged. Setting `decode=True` reverses the shift. Negative shifts and shifts larger than 25 wrap around.

## Files
- `cipher.py`: the `caesar_cipher` function
- `main.py`: asks for a message and a shift, then prints the encoded and decoded text

## How to run
Requires Python 3.
```bash
python main.py
```

## Example
```
Enter a message: Hello World!
Enter a shift: 3
Encoded: KHOOR ZRUOG!
Decoded: HELLO WORLD!
```

## How it works
1. The shift is wrapped with `shift % 26`, so any integer works.
2. The alphabet is rotated with slicing: `abc[shift:] + abc[:shift]`.
3. `dict(zip(abc, new_abc))` builds a lookup table from each plain letter to its shifted letter.
4. Each character is looked up. Anything not in the table is added unchanged.

## What it demonstrates
- **Functions with a default parameter:** `decode=False`, so one function does both directions.
- **Modules:** `main.py` imports the function from `cipher.py`.
- **String slicing and `zip`:** the rotated alphabet and the lookup table.
- **Dictionaries:** one lookup per character.
- **The modulo operator** for wrapping around the alphabet.
- **Docstrings** for parameters, return value and special cases.

## Known limitations
- Output is always uppercase, so the original capitalisation is lost.
- `main.py` crashes if the shift is not a whole number.

## Possible improvements
- Preserve upper and lower case.
- Ask again when the shift isn't a number (`try`/`except`).
- Add automated tests.
