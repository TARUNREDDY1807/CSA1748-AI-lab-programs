% BASE CASE: Moving 0 disks requires no moves.
hanoi(0, _, _, _) :- !.

% RECURSIVE CASE: Moving N disks
hanoi(N, Source, Auxiliary, Destination) :-
    N > 0,
    N1 is N - 1,

    % 1. Move N-1 disks from Source to Auxiliary
    hanoi(N1, Source, Destination, Auxiliary),

    % 2. Move the Nth disk from Source to Destination
    move(N, Source, Destination),

    % 3. Move N-1 disks from Auxiliary to Destination
    hanoi(N1, Auxiliary, Source, Destination).

% Predicate to display the move.
move(DiskNumber, PegA, PegB) :-
    format('Move disk ~w from peg ~w to peg ~w.~n', [DiskNumber, PegA, PegB]).
