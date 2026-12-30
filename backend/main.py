from rag_pipeline import generate_rag_response


def main():
    print("Welcome to EduPilot AI")
    print("Type 'exit' to close the application")

    while True:

        prompt = input("\nYou: ").strip()

        if prompt.lower() == "exit":
            print("Goodbye!")
            break

        if not prompt:
            print("Please enter a valid question.")
            continue

        try:
            
            
            answer = answer = generate_rag_response(prompt)

            if not answer:
                print("No response received.")
                continue

            print(f"\nEduPilot AI: {answer}")

        except Exception as error:
            print("\nSomething went wrong. Please try again later.")
            print(f"Error type: {type(error).__name__}")


if __name__ == "__main__":
    main()