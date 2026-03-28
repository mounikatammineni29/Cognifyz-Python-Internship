#level 2 task-5
def cou_words(filename):
    try:
        with open(filename,"r") as file:
            words=file.read().lower().split()
        counts={}
        for word in words:
            word=word.strip(".,!?:;")
            if word in counts:
                count[word] +=1
            else:
                counts[word] = 1
        for word in sorted(counts.keys()):
            print(f"{word}:{counts[word]}")
    except FileNotFoundError:
        print("file not found")
cou_words("data.txt")
            