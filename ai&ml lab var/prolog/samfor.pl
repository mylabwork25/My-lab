:- dynamic fact/1.
fact(sun_is_shining).
fact(it_is_day).

rule([sun_is_shining, it_is_day], it_is_bright).
rule([it_is_bright], go_outside).

forward_chain :-
    new_fact(F),
    \+fact(F),
    assert(fact(F)),
    write('Derived: '), writeln(F),
    forward_chain.

forword_chain :- !.

new_fact(F) :-
    rule(Conditions, F),
    all_true(Conditions).

all_true([]).
all_true([H|T]) :-
   fact(H),
   all_true(T).
