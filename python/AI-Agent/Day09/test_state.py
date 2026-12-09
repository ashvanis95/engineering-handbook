from state import *

state = create_state("Generate the password and tell me the current time.")
print("<====== Initial state =====>")
print(state)
add_action(state, "generate_password")
record_observation(
    state,
    "generate_password",
    "Password: X#8Lm@4P"
)
next_step(state)
print("\n State after one iteration")
print(state)
finish(
    state,
    "password:X#8Lm@4P\nCurrent Time: 3:41PM"
)
print("\nFinal state")
print(state)