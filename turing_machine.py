# Deps
from rich.console import Console
from rich.table import Table
# from rich.syntax import Syntax

import time
from typing_extensions import Optional, Any
from utils import BLANK, RIGHT, LEFT

# TODO: Define `demo_programs` = ...

console = Console()

class TapeCell:
    def __init__(
        self,
        value: Optional[str] = BLANK
    ):
        self.value = value
        self.left = None
        self.right = None

class StateConfig:
    def __init__(
        self,
        input_string: str,
        start_state: str,
        accepting_states: tuple[str, ...] = ('q_accept',),
        rejecting_states: tuple[str, ...] = ('q_reject',),
        transition_rules: Optional[dict[tuple[str, Any], tuple[str, Any, str]]] = None
    ):
        self.input_string = input_string
        self.current_state = start_state
        self.accepting_states = accepting_states
        self.rejecting_states = rejecting_states
        self.language = None
        self.head_cell = None
        self.tape_start_ptr = None
        self.transition_rules = transition_rules if transition_rules is not None else {}
        self.steps_taken = 0

class TuringMachine:
    def __init__(
        self,
        input_string: str,
        start_state: str,
        accepting_states: tuple[str, ...] = ('q_accept',),
        rejecting_states: tuple[str, ...] = ('q_reject',),
        transition_rules: Optional[dict[tuple[str, Any], tuple[str, Any, str]]] = None
    ):
        transition_rules = transition_rules if transition_rules is not None else {}

        self.init_state = StateConfig(
            input_string = input_string,
            start_state = start_state,
            accepting_states = accepting_states,
            rejecting_states = rejecting_states,
            transition_rules=transition_rules,
        )
        self.input_string = input_string
        self.current_state = start_state
        self.accepting_states = accepting_states
        self.rejecting_states = rejecting_states
        self.language = None
        self.head_cell = None
        self.tape_start_ptr = None
        self.transition_rules=transition_rules
        self.steps_taken = 0

        self.prepare()

    def reset(self, input_string: Optional[str] = None):
        self.input_string = (
            input_string
            if input_string is not None
            else self.init_state.input_string
        )

        self.current_state = self.init_state.current_state
        self.accepting_states = self.init_state.accepting_states
        self.rejecting_states = self.init_state.rejecting_states
        self.transition_rules = self.init_state.transition_rules
        self.steps_taken = 0

        self.prepare()

    def prepare(self):
        # simple cases (early returns)
        if self.input_string is None:
            raise ValueError("input_string cannot be None")

        # define the language rules for the turing machine
        self.language = set(map(lambda x:x[1], self.transition_rules.keys()))
        if not set(self.input_string).issubset(self.language):
            raise ValueError(f'Experienced out of characters in language string, ensure input contains only: {self.language}')

        if self.input_string == '':
            self.head_cell = TapeCell(BLANK)
            self.tape_start_ptr = self.head_cell
            # self.language = set()
            return

        if len(self.input_string) == 1:
            print(f'single-char self.input_string: {self.input_string}')
            self.head_cell = TapeCell(self.input_string)
            self.tape_start_ptr = self.head_cell
            # self.language = set(self.input_string)
            return

        print(f'multichar self.input_string: {self.input_string}')
        # main preparation of tape
        self.head_cell = TapeCell(self.input_string[0])
        self.tape_start_ptr = self.head_cell
        cell = self.head_cell # pointer to starting TapeCell
        for i in self.input_string[1:]:
            new_cell = TapeCell(i)
            cell.right = new_cell
            cell.right.left = cell
            cell = cell.right
        # Language
        # self.language = set(self.input_string) # freeze the language set, no OutOfLang will be allowed afterwards

    def take_step(self):
        if self.current_state in self.rejecting_states:
            return 1 # halt machine (reject)
        if self.current_state in self.accepting_states:
            return 0 # halt machine (accept)
        if self.transition_rules == {}:
            return 1 # halt machine (reject)

        # next_info = self.transition_rules[(self.current_state, self.head_cell.value)]
        key = (self.current_state, self.head_cell.value)

        if key not in self.transition_rules:
            raise ValueError(
                f"No transition defined for state={self.current_state!r}, "
                f"symbol={self.head_cell.value!r}"
            )

        next_info = self.transition_rules[key]
        new_state, new_head_value, new_direction = next_info
        new_direction = new_direction.strip().lower()
        if new_direction not in (LEFT, RIGHT):
            raise ValueError(f"`direction` in transition rules must be either {LEFT} or {RIGHT}. Received invalid direction: {new_direction} for rule {(self.current_state, self.head_cell.value)}")

        self.current_state, self.head_cell.value = new_state, new_head_value
        if new_direction == LEFT:
            if self.head_cell.left is None:
                new_blank_cell = TapeCell(BLANK)
                self.head_cell.left = new_blank_cell
                self.tape_start_ptr = new_blank_cell
                self.head_cell.left.right = self.head_cell
            self.head_cell = self.head_cell.left
        else:
            if self.head_cell.right is None:
                new_blank_cell  = TapeCell(BLANK)
                self.head_cell.right = new_blank_cell
                self.head_cell.right.left = self.head_cell
            self.head_cell = self.head_cell.right

        # self.current_state, self.head_cell.value = new_state, new_head_value
        self.steps_taken += 1

    def take_steps(self, step_count: int = 1):
        if not isinstance(step_count, int):
            raise ValueError('`step_count` must be a positive (non-zero) integer')
        step_count = max(step_count, 0) # handles negative `step_count` values
        if step_count == 0:
            raise ValueError('`step_count` must be a positive (non-zero) integer')
        for _ in range(step_count):
            self.take_step()

    def run(self, verbose: bool = False, delay_ms: Optional[float] = 1000.0):
        while True:
            result = self.take_step()
            if result is not None:
                if verbose: print(['accepted', 'rejected'][result])
                return result

            if verbose:
                print(f'step {str(self.steps_taken):<5}: ', end='')
                self.read_tape(use_explicit_marker=False)

            if delay_ms is not None:
                time.sleep(delay_ms / 1000)

    def rerun(self, verbose: bool = False, delay_ms: Optional[float] = 1000.0):
        self.reset()
        self.run(verbose=verbose, delay_ms=delay_ms)

    def read_tape(
        self,
        use_explicit_marker=True,
        marker_char="*",
        marker_col="red",
        use_connector=False
    ):
        connector = ' '
        if use_connector:
            connector = " [cyan]->[/cyan] "
        valid_marker_cols = ('red', 'green', 'yellow')
        if marker_col not in valid_marker_cols:
            raise ValueError(f'`marker_col` must be either of {valid_marker_cols}')
        cell = self.tape_start_ptr
        tape_seq = []
        tape_idx = None

        while cell is not None:
            tape_seq.append(cell.value)

            if self.head_cell is cell:
                tape_idx = len(tape_seq) - 1

            cell = cell.right

        # Simple one-line representation
        if not use_explicit_marker:
            output = connector.join(
                (
                    f"[{marker_col}]{str(value)}[/{marker_col}]"
                    if idx == tape_idx
                    else f"[default]{str(value)}[/default]"
                )
                for idx, value in enumerate(tape_seq)
            )

            # console.print(f'[purple]<- [/purple]{output}[purple] ->[/purple]')
            console.print(f"{output}")
            return tape_seq, tape_idx

        # Explicit marker row
        table = Table.grid(padding=(0, 1))

        marker_row = [
            (
                f"[{marker_col}]{marker_char}[/{marker_col}]"
                if idx == tape_idx
                else ""
            )
            for idx in range(len(tape_seq))
        ]

        table.add_row(*marker_row)
        table.add_row(*(str(value) for value in tape_seq))

        console.print(table)

        return tape_seq, tape_idx
