class Solution:
    def frequencySort(self, s: str) -> str:
        # d = {}
        # for el in s:
        #     if el in d:
        #         d[el] += 1

        #     else:
        #         d[el] = 1

        # d = dict(sorted(d.items(), key=lambda item: item[1]))

        # ans = ""
        # for el in d:
        #     ans += el * d[el]

        # return ans[::-1]

        d = {}
        for el in s:
            d[el] = d.get(el, 0) + 1

        bucket = [[] for _ in range(len(s)+1)]

        for ch, freq in d.items():
            bucket[freq].append(ch)

        ans = []
        for i in range(len(bucket)-1, 0, -1):
            for el in bucket[i]:
                ans.append(el * i)

        return "".join(ans)