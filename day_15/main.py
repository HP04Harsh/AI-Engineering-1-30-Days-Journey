from validation import validate_task
from permissions import is_tool_allowed
from manager import run_manager
from logger import logger

def main():
    print("*" * 50)
    print("   PRODUCTION-READY MULTI-AGENT SYSTEM (DAY 15)")
    print("*" * 50)

    user_input = input("\nEnter your task: ")

    try:
        valid_task = validate_task(user_input)
    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        print(f"\nError: {e}")
        return

    print("\nSecurity Check (Tool Permissions):")
    print(" - Can 'research' agent read file?", is_tool_allowed("research", "read_file"))
    print(" - Can 'research' agent delete file?", is_tool_allowed("research", "delete_file"))
    print("-" * 50 + "\n")

    try:
        final_state = run_manager(valid_task)
    except RuntimeError as re:
        logger.error(f"System Failure: {re}")
        print(f"\nSystem Failure: {re}")
        return

    print("\n" + "=" * 50)
    print("RESEARCH RESULTS:\n")
    print(final_state["research"])
    print("=" * 50)
    print("GENERATED PYTHON CODE:\n")
    print(final_state["code"])
    print("=" * 50)
    print("CODE REVIEW:")
    if final_state["review"]:
        print("Status  :", final_state["review"].get("status"))
        print("Feedback:", final_state["review"].get("feedback"))
    print("=" * 50)

if __name__ == "__main__":
    main()