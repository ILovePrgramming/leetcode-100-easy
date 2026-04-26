"""
LeetCode #13 — Roman to Integer (Easy) | Strings
PROBLEM: Convert Roman numeral string to integer.
INTUITION: If current < next → subtract, else add.
COMPLEXITY: Time O(n), Space O(1)
"""
def roman_to_int(s):
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total = 0
    for i in range(len(s)):
        if i+1 < len(s) and vals[s[i]] < vals[s[i+1]]: total -= vals[s[i]]
        else: total += vals[s[i]]
    return total

if __name__ == "__main__":
    assert roman_to_int("III") == 3
    assert roman_to_int("MCMXCIV") == 1994
    print("✓ All tests passed")
