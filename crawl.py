

from functools import reduce

words = ["Python", "is", "fun"]
sentence = reduce(lambda x, y: x + " " + y, words)
print(sentence)  # "Python is fun"