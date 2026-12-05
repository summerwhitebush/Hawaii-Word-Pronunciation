# Hawaii-Word-Pronunciation
A Python CLI program that takes Hawaiian words or phrases as input, validates allowed characters, and outputs a syllable-by-syllable phonetic pronunciation guide.   

# Overview
Hawaiian uses 12 core characters—five vowels (a, e, i, o, u) and seven consonants (p, k, h, l, m, n, w), along with spaces and apostrophes ('). Rather than relying on simple string replacement, this program scans characters sequentially to apply vowel combination rules, multi-vowel clusters, contextual w pronunciations, and hard stops.   

# Key Features
Input Validation: Checks entries against valid Hawaiian characters (a, e, i, o, u, p, k, h, l, m, n, w), spaces, and apostrophes, flagging invalid characters and re-prompting the user.

Contextual w Pronunciation: Pronounces w as a v sound after i or e (e.g., iwa → Ee-vah) and as a w sound in other positions.

Vowel Combinations & Multi-Vowel Clusters: Evaluates two-vowel combinations (such as ai, ae, ao, au, ei, eu, iu, oi, ou, and ui) as well as longer vowel sequences like aia and uaai.

Word Breaks & Hard Stops: Preserves spaces between words and keeps apostrophes (') intact as hard stops (e.g., a'i → ah'ee).
Interactive Loop: Formats syllables with hyphens and capitalization, then prompts the user to enter another word (Y/YES or N/NO).

# Example Usage
Enter a Hawaiian word to pronounce ==> invalid
V is not a valid Hawaiian character

Enter a Hawaiian word to pronounce ==> aloha
ALOHA is pronounced Ah-loh-hah
Do you want to enter another word? Y/YES/N/NO ==> y

Enter a Hawaiian word to pronounce ==> E komo mai
E KOMO MAI is pronounced Eh koh-moh meye
