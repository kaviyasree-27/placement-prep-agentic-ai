import json


def load_dependencies():

    with open(
        "data/dependency_graph/concepts.json",
        "r"
    ) as file:

        return json.load(file)


def get_dependencies(topic):

    graph = load_dependencies()

    return graph.get(
        topic,
        []
    )