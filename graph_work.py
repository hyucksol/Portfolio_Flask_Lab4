from collections import defaultdict


def generate_edges(graph):
    edges = []
    for node in graph:
        for neighbour in graph[node]:
            edges.append((node, neighbour))
    return edges


def addEdge(graph, u, v):
    graph[u].append(v)


dict_graph = defaultdict(list)


def load_dict_sample():
    dict_graph.clear()
    sample = {
        'a': ['c'],
        'b': ['c', 'e'],
        'c': ['a', 'b', 'd', 'e'],
        'd': ['c'],
        'e': ['c', 'b'],
        'f': [],
    }
    for node, neighbours in sample.items():
        dict_graph[node] = list(neighbours)


class Vertex:
    def __init__(self, key):
        self.id = key
        self.connectedTo = {}

    def addNeighbor(self, nbr, weight=0):
        self.connectedTo[nbr] = weight

    def __str__(self):
        return str(self.id) + ' connectedTo: ' + str([x.id for x in self.connectedTo])

    def getConnections(self):
        return self.connectedTo.keys()

    def getId(self):
        return self.id

    def getWeight(self, nbr):
        return self.connectedTo[nbr]


class Graph:
    def __init__(self):
        self.vertList = {}
        self.numVertices = 0

    def addVertex(self, key):
        if key in self.vertList:
            return self.vertList[key]
        self.numVertices += 1
        newVertex = Vertex(key)
        self.vertList[key] = newVertex
        return newVertex

    def getVertex(self, n):
        return self.vertList.get(n)

    def __contains__(self, n):
        return n in self.vertList

    def addEdge(self, f, t, weight=0):
        if f not in self.vertList:
            self.addVertex(f)
        if t not in self.vertList:
            self.addVertex(t)
        self.vertList[f].addNeighbor(self.vertList[t], weight)

    def getVertices(self):
        return list(self.vertList.keys())

    def __iter__(self):
        return iter(self.vertList.values())


oop_graph = Graph()


def load_oop_sample():
    global oop_graph
    g = Graph()
    for i in range(6):
        g.addVertex(i)
    for u, v, w in [
        (0, 1, 5), (0, 5, 2), (1, 2, 4), (2, 3, 9),
        (3, 4, 7), (3, 5, 3), (4, 0, 1), (5, 4, 8), (5, 2, 1),
    ]:
        g.addEdge(u, v, w)
    oop_graph = g


def load_sample():
    load_dict_sample()
    load_oop_sample()


load_sample()


def _parse_key(raw):
    text = (raw or '').strip()
    if not text:
        return ''
    return int(text) if text.isdigit() else text


def _parse_weight(raw):
    text = (raw or '').strip()
    if not text:
        return 0
    val = float(text)
    return int(val) if val.is_integer() else val


def handle(form):
    mode = form.get('mode', 'oop')
    if mode not in ('oop', 'dict'):
        mode = 'oop'
    action = form.get('action')
    u_raw = (form.get('u') or '').strip()
    v_raw = (form.get('v') or '').strip()
    message = None

    if mode == 'dict':
        if action == 'add_node':
            if not u_raw:
                message = "Type a node name first."
            else:
                dict_graph.setdefault(u_raw, [])
                message = f"Node '{u_raw}' added to dictionary graph."
        elif action == 'add_edge':
            if not u_raw or not v_raw:
                message = "Type both u and v."
            else:
                addEdge(dict_graph, u_raw, v_raw)
                if form.get('bidir'):
                    addEdge(dict_graph, v_raw, u_raw)
                message = f"Added edge {u_raw} -> {v_raw}."
        elif action == 'load_sample':
            load_dict_sample()
            message = "Loaded dictionary sample graph (a-f)."
        elif action == 'clear':
            dict_graph.clear()
            message = "Dictionary graph cleared."
    else:
        u = _parse_key(u_raw)
        v = _parse_key(v_raw)
        if action == 'add_vertex':
            if u == '':
                message = "Type a vertex key first."
            else:
                oop_graph.addVertex(u)
                message = f"Vertex '{u}' ready."
        elif action == 'add_edge':
            if u == '' or v == '':
                message = "Type both u and v."
            else:
                try:
                    weight = _parse_weight(form.get('weight'))
                    oop_graph.addEdge(u, v, weight)
                    if form.get('bidir'):
                        oop_graph.addEdge(v, u, weight)
                    message = f"Added edge {u} -> {v} (weight {weight})."
                except ValueError:
                    message = "Weight must be a valid number."
        elif action == 'load_sample':
            load_oop_sample()
            message = "Loaded OOP weighted sample graph (0-5)."
        elif action == 'clear':
            oop_graph.vertList.clear()
            oop_graph.numVertices = 0
            message = "OOP graph cleared."

    return {'graph_message': message, 'graph_mode': mode}


def state():
    dict_nodes = sorted(dict_graph.keys())
    dict_adj = {node: list(dict_graph[node]) for node in dict_nodes}
    dict_edges = generate_edges(dict_adj)

    oop_edges = []
    oop_adj = {}
    for v in oop_graph:
        v_id = v.getId()
        nbrs = []
        for w in v.getConnections():
            w_id = w.getId()
            wt = v.getWeight(w)
            oop_edges.append((v_id, w_id, wt))
            nbrs.append(f"{w_id}({wt})")
        oop_adj[v_id] = nbrs

    return {
        'graph_mode': 'oop',
        'dict_adj': dict_adj,
        'dict_edges': dict_edges,
        'dict_edge_count': len(dict_edges),
        'oop_vertices': oop_graph.getVertices(),
        'oop_num_vertices': oop_graph.numVertices,
        'oop_adj': oop_adj,
        'oop_edges': oop_edges,
        'oop_edge_count': len(oop_edges),
    }