def await_user_review(state):
    print("\nBook Title: ", state.get("title", "Untitled Book"))
    print("\nOutline Preview:\n")
    print(state.get("outline", "[No outline generated]"))
    user_input = input("\nDo you want to proceed? (y/n): ").strip().lower()

    if user_input == "y":
        state["user_confirmed"] = True
    else:
        print("\n You can now manually modify the outline or rerun the outline agent.")
        state["user_confirmed"] = False

    return state
