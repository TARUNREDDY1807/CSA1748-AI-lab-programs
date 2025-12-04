edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(d, goal).
edge(e, goal).
edge(f, goal).
heuristic(a, 6).
heuristic(b, 4).
heuristic(c, 2).
heuristic(d, 1).
heuristic(e, 1).
heuristic(f, 1).
heuristic(goal, 0).
best_first(Start, Goal, Path) :-
    best([Start], Goal, [], Path).
best([Goal|_], Goal, Visited, [Goal|Visited]).
best([Node|_], Goal, Visited, Path) :-
    Node \= Goal,
    edge(Node, Next),
    \+ member(Next, Visited),
    best([Next], Goal, [Node|Visited], Path).