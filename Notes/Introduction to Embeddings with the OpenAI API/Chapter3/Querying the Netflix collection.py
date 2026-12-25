data = [
    {
        "id": "s1001",
        "document": "Title: Cats & Dogs (Movie)\nDescription: A look at the top-secret, high-tech espionage war going on between cats and dogs, of which their human owners are blissfully unaware.",
    },
    {
        "id": "s6884",
        "document": 'Title: Goosebumps 2: Haunted Halloween (Movie)\nDescription: Three teens spend their Halloween trying to stop a magical book, which brings characters from the "Goosebumps" novels to life.\nCategories: Children & Family Movies, Comedies',
    },
]

new = []

com = [i["id"] for i in data]

for i in data:
    new.append(i["id"])

print(new)
print(com)
