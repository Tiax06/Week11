from database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._lista_autori = [] #è sempre bene crearsi una lista vuota
        self._dizionario_autori = {} #è sempre bene crearsi un dizionario vuoto
        self._grafo = None #inizializzo il grafo


    def createGraph(self):
        if len(self._lista_autori) != 0: #evita di ripetere le operazioni(di rileggere la lista)
            pass #in questo caso non faccio niente
        else:
            self._lista_autori = DAO.read_all_authors() #per completare la lista
            for a in self._lista_autori: #per completare il dizionario
                self._dizionario_autori[a.author_id] = a

        #posso iniziare a costruire il grafo
        if self._grafo is not None:
            return self._grafo #restituisco il grafo se il grafo c'è già

        self._grafo = nx.Graph() #lo costruisco se non c'è
        #aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori) #crea i nodi del grafo usando la lista di autori

        #aggiungo gli archi
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            self._grafo.add_edge(c.a1, c.a2, p=c.p)

        return self._grafo

    def createGraphWithSimpleSQL(self):
        if len(self._lista_autori) != 0: #evita di ripetere le operazioni(di rileggere la lista)
            pass #in questo caso non faccio niente
        else:
            self._lista_autori = DAO.read_all_authors() #per completare la lista
            for a in self._lista_autori: #per completare il dizionario
                self._dizionario_autori[a.author_id] = a

        #posso iniziare a costruire il grafo
        if self._grafo is not None:
            return self._grafo #restituisco il grafo se il grafo c'è già

        self._grafo = nx.Graph() #lo costruisco se non c'è
        #aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori) #crea i nodi del grafo usando la lista di autori

        #aggiungo gli archi (con la query semplice di SQL)
        authorships = DAO.read_all_authorships()

        #creo un dizionario dove ogni chiave è l'id pubblicazione, e per ogni pubblicazione memorizzo una lista di oggetti di tipo autore
        authors_by_publication = {}
        for row in authorships:
            publication_id = row["publication_id"]
            author_id = row["author_id"]
            if publication_id not in authors_by_publication: #se la lista non c'è ancora
                authors_by_publication[publication_id] = [] #la creo, vuota

            authors_by_publication[publication_id].append(self._dizionario_autori[author_id]) #popolo

        for coauthors in authors_by_publication.values():
            for i in range(0, len(coauthors)):
                for j in range(i+1, len(coauthors)):
                    a1 = coauthors[i]
                    a2 = coauthors[j]
                    if self._grafo.has_edge(a1, a2):
                        self._grafo[a1][a2]["p"] += 1
                    else:
                        self._grafo.add_edge(a1, a2, p= 1)

        return self._grafo


    def getTopCollaborations(self):
        collabs = DAO.read_all_collaborations(self._dizionario_autori)

        sorted_collabs = sorted(collabs, key=lambda c: c.p, reverse=True)
        top_collabs = []
        for i in range (0, 20):
            top_collabs.append(sorted_collabs[i])

        return top_collabs

    def get_authorships(self):
        rows = DAO.read_all_authorships()
        for row in rows:
            publication_id = row["publication_id"]
            author_id = row["author_id"]
            print(f"{publication_id}\t{author_id}")

    #all'esame questa scorciatoia non la potrò usare perchè mi chiederanno magari di prendere determinati nodi e networkx non lo sa fare
    def calcolaComponenteConnessa(self, nodo_sorgente):

        albero = nx.dfs_tree(self._grafo, nodo_sorgente) #resituisce una visita ad "albero"
        return albero


    #quindi dovrò usare una funzione simile a questa(cambia in base al testo, ecc)
    def visita_in_profondita_ricorsiva(self, nodo_sorgente):

        visitati = set() #insieme che uso per tenere traccia dei nodi già visitati
        elenco_nodi = [] #lista che terrà in ordine i nodi dell'albero di visita

        def ricorsione(nodo):

            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self._grafo.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        ricorsione(nodo_sorgente) #faccio partire la ricorsione
        return elenco_nodi