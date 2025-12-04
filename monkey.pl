move(state(door, window, floor, no),
     walk_to_middle,
     state(middle, window, floor, no)).

move(state(middle, window, floor, no),
     push_box,
     state(middle, middle, floor, no)).

move(state(middle, middle, floor, no),
     climb_box,
     state(middle, middle, onbox, no)).

move(state(middle, middle, onbox, no),
     grab_banana,
     state(middle, middle, onbox, yes)).

goal(state(_, _, _, yes)).

solve(State) :-
    goal(State),
    write('Monkey got the banana!'), !.

solve(State) :-
    move(State, Action, NewState),
    write(Action), nl,
    solve(NewState).