from typing import Any
from types import SimpleNamespace
from utils import BLANK, RIGHT, LEFT

transition_rules: dict[tuple[str, Any], tuple[str, Any, str]] = {
    # q_even:
    # So far we have seen an even number of 0s.
    ('q_even', '0'):    ('q_odd', '0', RIGHT),
    ('q_even', '1'):    ('q_even', '1', RIGHT),
    ('q_even', BLANK):  ('q_accept', BLANK, RIGHT),

    # q_odd:
    # So far we have seen an odd number of 0s.
    ('q_odd', '0'):     ('q_even', '0', RIGHT),
    ('q_odd', '1'):     ('q_odd', '1', RIGHT),
    ('q_odd', BLANK):   ('q_reject', BLANK, RIGHT),
}

start_state = 'q_even'
accepting_states = ('q_accept',)
rejecting_states = ('q_reject',)

program = SimpleNamespace(
    transition_rules=transition_rules,
    start_state=start_state,
    accepting_states=accepting_states,
    rejecting_states=rejecting_states,
)