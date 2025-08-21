import csv

DEFAULT_NAME = 'test.txt'
f = open(DEFAULT_NAME)
file_name= f.name[0:f.name.find(".")]
s=f.read()
# print(s)
def count_words(s: str):
    """
    returns dict with count of words
    """
    dict = {}
    words = s.strip().split(' ')
    trimmedWords = [word if word.find("'")==-1 else word[0:word.find("'")] for word in words]
    for word in trimmedWords:

        dict[word]=dict.get(word,0)+1
    return dict

word_count = count_words(s)


with open(f'{file_name}_word_count.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["word","count"])
    for word,count in word_count.items():
        writer.writerow([word,count])
