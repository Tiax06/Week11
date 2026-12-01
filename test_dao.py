from database.DAO import DAO

authors = DAO.read_all_authors()
#se voglio ordinarli:
#sorted_authors = sorted(authors) , però devo aggiungere alla classe Author una funzione __lt__

for author in authors:
    print(author)

rows = DAO.read_all_collaborations()
for row in rows:
    print(row)