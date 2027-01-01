class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c: set() for w in words for c in w}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visited = {}
        res = []

        def dfs(char):
            if char in visited:
                return visited[char]

            visited[char] = True

            for neighChar in adj[char]:
                if dfs(neighChar):
                    return True

            visited[char] = False
            res.append(char)

        for char in adj:
            if dfs(char):
                return ""

        res.reverse()
        return "".join(res)

"""class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c:set() for w in words for c in w}
        
        for i in range(len(words) - 1):
            for c1, c2 in zip(words[i], words[i + 1]):
                minLen = min(len(c1), len(c2))
                if len(c1) > len(c2) and c1[ :minLen] == c2[ :minLen]:
                    return ""
                if c1 != c2:
                    adj[c1].add(c2)

        topSort = []
        visited = set()
        path = set()
        print (adj)
        def dfs(c):
            #print("in dfs : ", c)
            if c in path:
                return False
            if c in visited:
                return True
            
            visited.add(c)
            path.add(c)

            for nei in adj[c]:
                if not dfs(nei):
                    return False
            
            topSort.append(c)
            print(topSort)
            path.remove(c)

            return True

        for c in adj:
            if not dfs(c):
                return ""
       

        topSort.reverse()
        res = ""
        for c in topSort:
            res += c

        return res
"""       