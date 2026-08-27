from typing import Any
from types import SimpleNamespace
from utils import BLANK, RIGHT, LEFT

transition_rules: dict[tuple[str, Any], tuple[str, Any, str]] = {
    # q_start:
    # Find the first unprocessed symbol.
    # If 0 -> mark it X and search for a 1.
    # If 1 -> mark it X and search for a 0.
    ('q_start', 'X'):    ('q_start', 'X', RIGHT),
    ('q_start', '0'):    ('q_seek1', 'X', RIGHT),
    ('q_start', '1'):    ('q_seek0', 'X', RIGHT),
    ('q_start', BLANK):  ('q_accept', BLANK, RIGHT),

    # q_seek1:
    # We removed a 0, so find an unprocessed 1.
    ('q_seek1', 'X'):    ('q_seek1', 'X', RIGHT),
    ('q_seek1', '0'):    ('q_seek1', '0', RIGHT),
    ('q_seek1', '1'):    ('q_return', 'X', LEFT),
    ('q_seek1', BLANK):  ('q_reject', BLANK, RIGHT),

    # q_seek0:
    # We removed a 1, so find an unprocessed 0.
    ('q_seek0', 'X'):    ('q_seek0', 'X', RIGHT),
    ('q_seek0', '1'):    ('q_seek0', '1', RIGHT),
    ('q_seek0', '0'):    ('q_return', 'X', LEFT),
    ('q_seek0', BLANK):  ('q_reject', BLANK, RIGHT),

    # q_return:
    # Return to the left edge.
    ('q_return', '0'):   ('q_return', '0', LEFT),
    ('q_return', '1'):   ('q_return', '1', LEFT),
    ('q_return', 'X'):   ('q_return', 'X', LEFT),
    ('q_return', BLANK): ('q_start', BLANK, RIGHT),
}

start_state = 'q_start'
accepting_states = ('q_accept',)
rejecting_states = ('q_reject',)

program = SimpleNamespace(
    transition_rules=transition_rules,
    start_state=start_state,
    accepting_states=accepting_states,
    rejecting_states=rejecting_states,
)