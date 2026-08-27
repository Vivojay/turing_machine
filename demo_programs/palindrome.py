from typing import Any
from types import SimpleNamespace
from utils import BLANK, RIGHT, LEFT

transition_rules: dict[tuple[str, Any], tuple[str, Any, str]] = {
    # q_start: find leftmost unprocessed symbol
    ('q_start', 'X'):    ('q_start', 'X', RIGHT),
    ('q_start', '0'):    ('q_seek0', 'X', RIGHT),
    ('q_start', '1'):    ('q_seek1', 'X', RIGHT),
    ('q_start', BLANK):  ('q_accept', BLANK, RIGHT),

    # q_seek0: move to right end, remembering left symbol was '0'
    ('q_seek0', '0'):    ('q_seek0', '0', RIGHT),
    ('q_seek0', '1'):    ('q_seek0', '1', RIGHT),
    ('q_seek0', 'X'):    ('q_seek0', 'X', RIGHT),
    ('q_seek0', BLANK):  ('q_check0', BLANK, LEFT),

    # q_check0: find rightmost unprocessed symbol and require '0'
    ('q_check0', 'X'):   ('q_check0', 'X', LEFT),
    ('q_check0', '0'):   ('q_return', 'X', LEFT),
    ('q_check0', '1'):   ('q_reject', '1', RIGHT),
    ('q_check0', BLANK): ('q_accept', BLANK, RIGHT),

    # q_seek1: move to right end, remembering left symbol was '1'
    ('q_seek1', '0'):    ('q_seek1', '0', RIGHT),
    ('q_seek1', '1'):    ('q_seek1', '1', RIGHT),
    ('q_seek1', 'X'):    ('q_seek1', 'X', RIGHT),
    ('q_seek1', BLANK):  ('q_check1', BLANK, LEFT),

    # q_check1: find rightmost unprocessed symbol and require '1'
    ('q_check1', 'X'):   ('q_check1', 'X', LEFT),
    ('q_check1', '1'):   ('q_return', 'X', LEFT),
    ('q_check1', '0'):   ('q_reject', '0', RIGHT),
    ('q_check1', BLANK): ('q_accept', BLANK, RIGHT),

    # q_return: return to the left edge
    ('q_return', '0'):   ('q_return', '0', LEFT),
    ('q_return', '1'):   ('q_return', '1', LEFT),
    ('q_return', 'X'):   ('q_return', 'X', LEFT),
    ('q_return', BLANK): ('q_start', BLANK, RIGHT),
}

start_state='q_start'
accepting_states=('q_accept',)
rejecting_states=('q_reject',)

program = SimpleNamespace(
    transition_rules=transition_rules,
    start_state=start_state,
    accepting_states=accepting_states,
    rejecting_states=rejecting_states,
)
