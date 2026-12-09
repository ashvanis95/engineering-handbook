from state import *


async def run_agent_loop(
        user_request, planner, execute_action, format_answer, tools, client
):
    state = create_state(user_request)

    while can_continue(state):
        action = planner(state, tools)
        print("Planner selected:", action)
        if action == "FINISH":
            answer = format_answer(state)
            finish(state, answer)
            break

        obeservation = await execute_action(action, state, client)

        add_action(state, action)

        record_observation(
            state, action, obeservation
        )

        next_step(state)

        return state