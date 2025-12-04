% --- 1. Gender Definitions (Facts) ---

female(pam).
female(liz).
female(ann).
female(pat).

male(tom).
male(bob).
male(jim).

% --- 2. Parent-Child Relations (Facts - Plausible Structure) ---
% Format: parent(Parent, Child).

% Generation 1 (Eldest)
parent(pam, tom).  % Pam is Tom's mother
parent(tom, liz).  % Tom is Liz's father

% Generation 2
parent(bob, liz).  % Bob is Liz's father
parent(bob, jim).  % Bob is Jim's father
parent(liz, ann).  % Liz is Ann's mother
parent(jim, pat).  % Jim is Pat's father

% --- 3. Fundamental Relations ---

% Define the "mother" relation
mother(Mother, Child) :-
    parent(Mother, Child),
    female(Mother).

% Define the "father" relation
father(Father, Child) :-
    parent(Father, Child),
    male(Father).

% --- 4. Grandparent Relations ---

% Define the "grandfather" relation
grandfather(Grandfather, Child) :-
    parent(Grandfather, Parent),
    male(Grandfather),
    parent(Parent, Child).

% Define the "grandmother" relation
grandmother(Grandmother, Child) :-
    parent(Grandmother, Parent),
    female(Grandmother),
    parent(Parent, Child).

% --- 5. Sibling Relations ---

% Define the "sibling" helper relation: X and Y are siblings if they share a parent,
% and X is not the same person as Y.
sibling(X, Y) :-
    parent(P, X),
    parent(P, Y),
    X \= Y. % Ensure X and Y are different people

% Define the "sister" relation
sister(Sister, Person) :-
    sibling(Sister, Person),
    female(Sister).

% Define the "brother" relation
brother(Brother, Person) :-
    sibling(Brother, Person),
    male(Brother).
