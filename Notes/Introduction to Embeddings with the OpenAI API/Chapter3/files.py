import csv

ids = []
documents = []
metadatas = []


# with open("netflix_titles_1000.csv") as csvfile:
#     reader = csv.DictReader(csvfile)
#     for i, row in enumerate(reader):
#         ids.append(row["show_id"])
#         text = f"Title: {row['title']} ({row['type']})\nDescription: {row['description']}\nCategories: {row['listed_in']}"
#         documents.append(text)

# for num, i in enumerate(documents):
#     print(f"{num}- {i}", end="\n\n")

with open("netflix_titles_1000.csv") as csvfile:
    reader = csv.DictReader(csvfile)
    for i, row in enumerate(reader):
        ids.append(row["show_id"])
        metadatas.append(
            {"type": row["type"], "release_year": int(row["release_year"])}
        )
print(reader)
