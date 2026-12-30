from agent import run_agent


def main():

    print("=" * 50)
    print("Welcome to EduPilot AI")
    print("Your AI-Powered Educational Assistant")
    print("Type 'exit' to close the application.")
    print("=" * 50)

    while True:

        try:

            user_input = input("\nYou: ").strip()

            # Exit application
            if user_input.lower() in ["exit", "quit"]:

                print("\nEduPilot AI: Goodbye!")
                break

            # Prevent empty questions
            if not user_input:

                print(
                    "\nEduPilot AI: Please enter a question."
                )
                continue

            # Execute AI agent
            answer = run_agent(user_input)

            # Display response
            if not answer:

                print(
                    "\nEduPilot AI: No response received."
                )
                continue

            print(f"\nEduPilot AI: {answer}")

        except (KeyboardInterrupt, EOFError):

            print("\nEduPilot AI: Goodbye!")
            break

        except Exception as error:

            print(
                "\nEduPilot AI: Something went wrong. "
                "Please try again."
            )

            print("Error type:", type(error).__name__)


if __name__ == "__main__":
    main()