class Solution:
    def frequencySort(self, s: str) -> str:
        d = {}
        for el in s:
            if el in d:
                d[el] += 1

            else:
                d[el] = 1

        d = dict(sorted(d.items(), key=lambda item: item[1]))

        ans = ""
        for el in d:
            ans += el * d[el]

        return ans[::-1]