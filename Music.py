vote = input("Enter a musician: ").lower()
done = "done"
artistlist = {}
artistcount = 0
while vote != done:
    if vote in artistlist:
        artistlist[vote] += 1
    else:
        artistlist[vote] = 1
    vote = input("Enter a musician: ").lower()
print()
print("Votes")
print("-------------")
for artist in sorted(artistlist):
    print(f"- {artist.title()}: {artistlist[artist]}")
