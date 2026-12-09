vote = input("Enter a musician: ")
done = "done"
artistlist = {}
artistcount = 0
while vote != done:
    if vote in artistlist:
        
        artistlist.update({vote: artistcount + 1})
        print(artistlist)
        
    else:
        artistlist.update({vote: artistcount + 1})
        print(artistlist)
    vote = input("Enter a musician: ")