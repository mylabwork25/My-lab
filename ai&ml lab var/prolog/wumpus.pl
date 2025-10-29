%world(size,wumpus,pit,gold)
world(4,(2,3),[(3,1),(4,4)],(2,2)).
adjacent((X,Y),(X1,Y)):-X1 is X+1.
adjacent((X,Y),(X1,Y)):-X1 is X-1,X-1>0.
adjacent((X,Y),(X,Y1)):-Y1 is Y+1.
adjacent((X,Y),(X,Y1)):-Y1 is Y-1,Y-1>0.
stench(Pos):-
    world(_,Wumpus,_,_),
    adjacent(Pos,Wumpus).
breeze(Pos):-
    world(_,_,Pits,_),
    member(Pit,Pits),
    adjacent(Pos,Pit).
glitter(Pos):-
    world(_,_,_,Gold),
    Pos=Gold.
safe(Pos):-
    \+stench(Pos),
    \+breeze(Pos),
    \+Wumpus,
    \+Pits.
move((X,Y),right,(X1,Y)):-
    world(Size,_,_,_),
    X1 is X+1,
    X1=<Size.
move((X,Y),left,(X1,Y)):-
    X1 is X-1,
    X1>0.
move((X,Y),up,(X,Y1)):-
    world(Size,_,_,_),
    Y1 is Y+1,
    Y1=<Size.
move((X,Y),down,(X,Y1)):-
    Y1 is Y-1,
    Y1>0.
safe_or_goal(Pos):-
    safe(Pos);
    glitter(Pos).
plan(Start,Plan):-
    plan(Start,[Start],Plan).
plan(Pos,_,[grab]):-
    glitter(Pos),!.
plan(Pos,Visited,[Move|Rest]):-
    move(Pos,Move,Next),
    safe_or_goal(Next),
    \+member(Next,Visited),
    plan(Next,[Next|Visited],Rest).

