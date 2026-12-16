# 4. Dicts (word counter)

# Given sentence = "the cat and the dog and the bird", build a dict that counts how many times each word appears. Expected result: {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}.
# Hint: .split() breaks text into words. Use .get(word, 0) + 1.

sentence = "the cat and the dog and the bird"
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)