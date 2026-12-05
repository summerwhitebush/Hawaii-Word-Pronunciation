def pronounce_hawaiian():
    VALID_CHARS = set("aeioupkhlmnw' ")
    VOWELS = set("aeiou")

    
    VOWEL_COMBOS = {
        "ai": "eye",
        "ae": "eye",
        "ao": "ow",
        "au": "ow",
        "ei": "ay",
        "eu": "eh-oo",
        "iu": "ew",
        "oi": "oy",
        "ou": "ow",
        "ui": "ooey",
    }

    
    SINGLE_VOWELS = {
        "a": "ah",
        "e": "eh",
        "i": "ee",
        "o": "oh",
        "u": "oo",
    }

    while True:
        word = input("Enter a hawaiian word to pronounce ==> ").strip()

        invalid_chars = [c for c in word.lower() if c not in VALID_CHARS]
        if invalid_chars:
            print(f"{invalid_chars[0].upper()} is not a valid hawaiian character")
            continue

        lower_word = word.lower()
        i = 0
        syllables = []
        current_syllable = ""

        while i < len(lower_word):
            char = lower_word[i]

            if char == " ":
                if current_syllable:
                    syllables.append(current_syllable)
                    current_syllable = ""
                syllables.append(" ")
                i += 1
                continue

            if char == "'":
                if current_syllable:
                    syllables.append(current_syllable)
                    current_syllable = ""
                current_syllable += "'"
                i += 1
                continue

            
            if char not in VOWELS:
                cons = char
                if char == "w":
                    prev_char = lower_word[i - 1] if i > 0 else ""
                    if prev_char in ("i", "e"):
                        cons = "v"
                    else:
                        cons = "w"
                current_syllable += cons
                i += 1
                continue

            
            matched = False
            for length in (3, 2):
                if i + length <= len(lower_word):
                    sub = lower_word[i : i + length]
                    if length == 2 and sub in VOWEL_COMBOS:
                        current_syllable += VOWEL_COMBOS[sub]
                        i += 2
                        matched = True
                        break
                    elif length == 3:
                        sub2_first = sub[:2]
                        sub2_last = sub[1:]
                        if sub2_first in VOWEL_COMBOS:
                            current_syllable += VOWEL_COMBOS[sub2_first]
                            i += 2
                            matched = True
                            break
                        elif sub2_last in VOWEL_COMBOS:
                            current_syllable += SINGLE_VOWELS[sub[0]]
                            i += 1
                            matched = True
                            break

            if not matched:
                current_syllable += SINGLE_VOWELS[char]
                i += 1

        if current_syllable:
            syllables.append(current_syllable)

        # 3. Format and capitalize output syllables
        formatted_parts = []
        for part in syllables:
            if part == " ":
                formatted_parts.append(" ")
            elif part.startswith("'"):
                formatted_parts.append(part)
            else:
                formatted_parts.append(part.capitalize())

        pronunciation = ""
        for part in formatted_parts:
            if part == " ":
                pronunciation += " "
            elif part.startswith("'"):
                pronunciation += part
            else:
                if (
                    pronunciation
                    and not pronunciation.endswith(" ")
                    and not pronunciation.endswith("'")
                ):
                    pronunciation += "-" + part
                else:
                    pronunciation += part

        print(f"{word.upper()} is pronounced {pronunciation}")

        
        while True:
            choice = input(
                "Do you want to enter another word? Y/YES/N/NO ==> "
            ).strip()
            upper_choice = choice.upper()
            if upper_choice in ("Y", "YES"):
                break
            elif upper_choice in ("N", "NO"):
                return
            else:
                print("Enter Y, YES, N or NO")


if __name__ == "__main__":
    pronounce_hawaiian()
