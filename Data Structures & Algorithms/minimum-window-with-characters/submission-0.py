
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left = 0
        right = 0
        toReturn = ""
        lenReturn = float('inf')
        freqT = {}
        freqS = {}
        present = 0

        for charT in t:
            freqT[charT] = freqT.get(charT, 0) + 1

        req = len(freqT)

        while right < len(s):

            freqS[s[right]] = freqS.get(s[right], 0) + 1

            if s[right] in freqT and freqS[s[right]] == freqT[s[right]]:
                present += 1

            right += 1

            while present == req:

                if (right - left) < lenReturn:
                    toReturn = s[left:right]
                    lenReturn = right - left

                freqS[s[left]] -= 1

                if s[left] in freqT and freqS[s[left]] < freqT[s[left]]:
                    present -= 1

                left += 1

        return toReturn
