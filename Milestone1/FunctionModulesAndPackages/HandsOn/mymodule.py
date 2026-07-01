def ispalindrome(name):
    if name == name[::-1]:
        return True
    return False

def count_the_vowels(name):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in name:
        if ch in vowels:
            count += 1
    return count

def frequency_of_letters(name):
    freq = {}
    for ch in name:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq