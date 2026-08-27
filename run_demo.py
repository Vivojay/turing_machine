from turing_machine import TuringMachine
from demo_programs.palindrome import program

# sample turing machine init
sample_input = '111100001111'
t = TuringMachine(input_string=sample_input,
                  rules=program.transition_rules,
                  start_state=program.start_state,
                  accepting_states=program.accepting_states,
                  rejecting_states=program.rejecting_states)
t.head_cell
t.prepare()
t.head_cell
t.read_tape()
t.head_cell.value

# t.run(verbose = True, delay_ms = 1000.0)
t.run(verbose = True, delay_ms = None)
