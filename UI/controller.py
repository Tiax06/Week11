import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear() #svuoto la lista
        self._view._lst_result.controls.append(
            ft.Text(f"Nodi: {grafo.number_of_nodes()}")
        )

        self._view._lst_result.controls.append(
            ft.Text(f"Archi: {grafo.number_of_edges()}")
        )
        self._view.update_page()

        top_collabs = self._model.getTopCollaborations()
        for collab in top_collabs:
            self._view._lst_result.controls.append(ft.Text(f"{collab}"))
        self._view.update_page()

    def handleConnectedComponent(self, e):
        if self._model._grafo is None:
            self._view.alert(f"devi prima creare il grafo!")
            return

        testo = self._view._txtAuthorId.value
        try:
            id_autore = int(testo)
        except:
            self._view.alert(f"devi inserire un intero!")
            return

        if id_autore not in self._model._dizionario_autori:
            self._view.alert(f"devi inserire un id valido!")
            return

        nodo_sorgente = self._model._dizionario_autori[id_autore]

        #albero = self._model.calcolaComponenteConnessa(nodo_sorgente)
        #print(albero.nodes)

        lista = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)
        print(lista)
