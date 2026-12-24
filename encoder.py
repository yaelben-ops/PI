#!/usr/bin/env python3
"""Encode any input text into several encodings.

Usage:
    python3 encoder.py "some text"     # encode one string and exit
    python3 encoder.py                 # interactive mode (empty line to quit)
"""
import base64
import sys

LEET = str.maketrans({
    "a": "4", "A": "4", "b": "8", "B": "8", "e": "3", "E": "3",
    "g": "9", "G": "9", "i": "1", "I": "1", "o": "0", "O": "0",
    "s": "5", "S": "5", "t": "7", "T": "7", "z": "2", "Z": "2",
})

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.", "!": "-.-.--",
    "/": "-..-.", "(": "-.--.", ")": "-.--.-", "&": ".-...", ":": "---...",
    ";": "-.-.-.", "=": "-...-", "+": ".-.-.", "-": "-....-", "_": "..--.-",
    '"': ".-..-.", "$": "...-..-", "@": ".--.-.",
    # Hebrew
    "א": ".-", "ב": "-...", "ג": "--.", "ד": "-..", "ה": "---", "ו": ".",
    "ז": "--..", "ח": "....", "ט": "..-", "י": "..", "כ": "-.-", "ך": "-.-",
    "ל": ".-..", "מ": "--", "ם": "--", "נ": "-.", "ן": "-.", "ס": "-.-.",
    "ע": ".---", "פ": ".--.", "ף": ".--.", "צ": ".--", "ץ": ".--",
    "ק": "--.-", "ר": ".-.", "ש": "...", "ת": "-",
}

B45_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"
B58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def leetspeak(text: str) -> str:
    return text.translate(LEET)


def b64(text: str) -> str:
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def url_percent(text: str) -> str:
    """Percent-encode every byte of the UTF-8 form (%XX)."""
    return "".join(f"%{b:02X}" for b in text.encode("utf-8"))


def url_unicode(text: str) -> str:
    r"""Encode every character as \uXXXX (UTF-16 code units, so emoji become pairs)."""
    data = text.encode("utf-16-be")
    return "".join(f"\\u{data[i]:02x}{data[i + 1]:02x}" for i in range(0, len(data), 2))


def b45(text: str) -> str:
    """Base45 as defined in RFC 9285."""
    data = text.encode("utf-8")
    out = []
    for i in range(0, len(data) - 1, 2):
        n = (data[i] << 8) | data[i + 1]
        n, c = divmod(n, 45)
        e, d = divmod(n, 45)
        out += [B45_ALPHABET[c], B45_ALPHABET[d], B45_ALPHABET[e]]
    if len(data) % 2:
        d, c = divmod(data[-1], 45)
        out += [B45_ALPHABET[c], B45_ALPHABET[d]]
    return "".join(out)


def b58(text: str) -> str:
    """Base58 with the Bitcoin alphabet."""
    data = text.encode("utf-8")
    n = int.from_bytes(data, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = B58_ALPHABET[r] + out
    leading_zeros = len(data) - len(data.lstrip(b"\x00"))
    return B58_ALPHABET[0] * leading_zeros + out


def binary(text: str) -> str:
    return " ".join(f"{b:08b}" for b in text.encode("utf-8"))


def morse(text: str) -> str:
    """Letters separated by a space, words by ' / '. Unsupported characters become '?'."""
    words = []
    for word in text.split():
        words.append(" ".join(MORSE.get(ch.upper(), "?") for ch in word))
    return " / ".join(words)


def html_entities(text: str) -> str:
    """Encode every character as a numeric HTML entity (&#NNN;)."""
    return "".join(f"&#{ord(ch)};" for ch in text)


def b85(text: str) -> str:
    """Ascii85 (Adobe variant, without the <~ ~> wrapper)."""
    return base64.a85encode(text.encode("utf-8")).decode("ascii")


ENCODERS = [
    ("Leetspeak", leetspeak),
    ("Base64", b64),
    ("URL (%)", url_percent),
    ("URL (\\u)", url_unicode),
    ("Base45", b45),
    ("Base58", b58),
    ("Binary", binary),
    ("Morse", morse),
    ("HTML", html_entities),
    ("Base85", b85),
]


def encode_all(text: str) -> dict:
    return {name: fn(text) for name, fn in ENCODERS}


def show(text: str) -> None:
    width = max(len(name) for name, _ in ENCODERS)
    for name, value in encode_all(text).items():
        print(f"{name:<{width}} : {value}")


def main() -> None:
    if len(sys.argv) > 1:
        show(" ".join(sys.argv[1:]))
        return
    print("Type text and press Enter (empty line to quit).")
    while True:
        try:
            text = input("\n> ")
        except (EOFError, KeyboardInterrupt):
            break
        if not text:
            break
        show(text)


if __name__ == "__main__":
    main()
