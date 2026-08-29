import sys
from turing_machine import TuringMachine
from demo_programs.palindrome import program


if __name__ == '__main__':
    # sample turing machine init
    sample_input = '111100001111'
    if len(sys.argv) > 1:
        sample_input = sys.argv[1]
    t = TuringMachine(input_string=sample_input,
                      transition_rules=program.transition_rules,
                      start_state=program.start_state,
                      accepting_states=program.accepting_states,
                      rejecting_states=program.rejecting_states)

    # t.run(verbose = True, delay_ms = 1000.0)
    t.run(verbose = True, delay_ms = None)
