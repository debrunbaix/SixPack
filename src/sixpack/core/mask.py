from sixpack.core.charset import CharType, classify


_TOKEN = {
    CharType.LOWER: "?l",
    CharType.UPPER: "?u",
    CharType.DIGIT: "?d",
    CharType.SPECIAL: "?s",
}


def mask(password: str) -> str:
    mask = "".join(_TOKEN[classify(c)] for c in password)
    #TODO: hybrid mask
    return mask
