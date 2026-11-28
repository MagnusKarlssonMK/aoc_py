"""
2021 day 12 - Passage Pathing

Represent the nodes in binary format as indexes to avoid string juggling, and a much faster
solution by using bitmasks for the edges in the graph. The graph is then traversed with a fairly
standard memoized DFS, with the addition of a bool for keeping track of any revisited small cave
for part 2.
"""

from typing import Final

START_IDX: Final = 0
END_IDX: Final = 1
INITIAL_SMALL_CAVES: Final = (1 << START_IDX) | (1 << END_IDX)


def node_id(
    name: str, ids: dict[str, int], graph: list[int], small_caves: int
) -> tuple[int, int]:
    if (n := ids.get(name)) is not None:
        return n, small_caves
    id = len(ids)
    if name.islower():
        small_caves |= 1 << id
    ids[name] = id
    graph.append(0)
    return id, small_caves


class InputData:
    def __init__(self, s: str) -> None:
        ids = {"start": START_IDX, "end": END_IDX}
        self.__graph = [0, 0]
        self.__small_caves = INITIAL_SMALL_CAVES
        for line in s.splitlines():
            node1, node2 = line.split("-")
            a, self.__small_caves = node_id(
                node1, ids, self.__graph, self.__small_caves
            )
            b, self.__small_caves = node_id(
                node2, ids, self.__graph, self.__small_caves
            )
            if a != END_IDX and b != START_IDX:
                self.__graph[a] |= 1 << b
            if a != START_IDX and b != END_IDX:
                self.__graph[b] |= 1 << a

    def walk(
        self,
        node: int,
        visited: int,
        can_revisit_small: bool,
        memo: dict[tuple[int, int, bool], int],
    ) -> int:
        if node == END_IDX:
            return 1

        key = (node, visited, can_revisit_small)
        if (v := memo.get(key)) is not None:
            return v

        node_val = 1 << node
        # Only small caves matter for the visit restriction, so large caves are left out of the
        # memo key state.
        new_visited = (
            visited | node_val if (node_val & self.__small_caves) != 0 else visited
        )
        result = 0
        neighbors = self.__graph[node]
        for new_node in range(neighbors.bit_length()):
            if ((neighbors >> new_node) & 1) == 0:
                continue
            if (node_val & self.__small_caves) == 0 or (node_val & visited) == 0:
                result += self.walk(new_node, new_visited, can_revisit_small, memo)
            elif can_revisit_small:
                result += self.walk(new_node, new_visited, False, memo)

        memo[key] = result
        return result


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = str(p.walk(START_IDX, 0, False, {}))
    if part in (None, 2):
        p2 = str(p.walk(START_IDX, 0, True, {}))

    return p1, p2
