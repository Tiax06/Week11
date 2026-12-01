from database.DAO import DAO
from model.model import Model

model = Model()
model.createGraph()
print(model._grafo)

collaborations = DAO.read_all_collaborations(model._dizionario_autori)
for collaboration in collaborations:
    print(collaboration)

model.get_authorships()

model.createGraphWithSimpleSQL()
print(model._grafo)