class Solution:

    def encode(self, strs: List[str]) -> str:

        results = ""

        results = "".join(str(len(word)) + "#" + word for word in strs)
        
        print(results)
        return results

    def decode(self, s: str) -> List[str]:

        results = []
        i = 0

        while i < len(s):
            j = s.find("#", i)

            move = int(s[i:j])
            i = j + 1

            word = s[i : i + move]
            results.append(word)

            i = j + move + 1 



        return results 




