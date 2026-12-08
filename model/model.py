import networkx as nx
from database.dao import DAO
from collections import deque

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni = []
        self._id_map = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()

        self._stazioni = DAO.read_all_stazioni()
        for s in self._stazioni:
            self._id_map[s.id] = s

        tratte = DAO.read_tratte_by_year(year)
        for row in tratte:
            u = self._id_map[row[0]]
            v = self._id_map[row[1]]
            self.G.add_edge(u, v)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return sorted(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return len(list(nx.connected_components(self.G)))

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)
        c = self.get_reachable_iterative(start)

        # Confronto rapido in console per verificare che tutte le tecniche trovino gli stessi nodi
        print(f"BFS NetworkX: {len(a)} | DFS ricorsiva: {len(b)} | Iterativa: {len(c)}")

        return b  # Puoi restituire a, b o c (hanno gli stessi nodi, cambia solo l'ordine)

    # --- TECNICA 1: NetworkX (bfs_tree / dfs_tree) ---
    def get_reachable_bfs_tree(self, start):
        albero = nx.bfs_tree(self.G, start)
        raggiungibili = list(albero.nodes())
        raggiungibili.remove(start)  # Escludo il nodo di partenza
        return raggiungibili

    # --- TECNICA 2: DFS Ricorsiva (stile Week 11) ---
    def get_reachable_recursive(self, start):
        visitati = set()
        elenco_nodi = []

        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        ricorsione(start)
        elenco_nodi.remove(start)  # Escludo il nodo di partenza
        return elenco_nodi

    # --- TECNICA 3: Algoritmo Iterativo (BFS con deque) ---
    def get_reachable_iterative(self, start):
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            nodo = da_visitare.popleft()
            if nodo not in visitati:
                visitati.append(nodo)
                for vicino in self.G.neighbors(nodo):
                    if vicino not in visitati:
                        da_visitare.append(vicino)

        visitati.remove(start)  # Escludo il nodo di partenza
        return visitati
