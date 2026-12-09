target_words = ["james", "london", "mi6", "classified", "paris", "midnight", "nuclear", "asset"]
doc = input()
for word in target_words:
    doc = doc.replace(word, "CLASSIFIED")   
print(doc)

