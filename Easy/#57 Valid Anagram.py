def is_anagram(s, t):
    arr1 = [0 for x in range(26)]
    arr2 = [0 for x in range(26)]
    for c in s:
        arr1[ord(c) - ord('a')] += 1
    for c in t:
        arr2[ord(c) - ord('a')] += 1
    for i in range(26):
        if arr1[i] != arr2[i]:
            return False
    return True