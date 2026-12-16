class Solution:
    def areSentencesSimilar(self, sentence1: list[str], sentence2: list[str], similarPairs: list[list[str]]) -> bool:
        if len(sentence1) != len(sentence2):
            return False
        
        sim = defaultdict(set)
        for w1, w2 in similarPairs:
            sim[w1].add(w2)
            sim[w2].add(w1)

        n = len(sentence1)
        for i in range(n):
            if sentence1[i] != sentence2[i] and sentence2[i] not in sim[sentence1[i]]:
                return False
        
        return True
