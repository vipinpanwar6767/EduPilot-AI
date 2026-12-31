"""Run from the EduPilot-AI folder with python backend/main.py."""
import re
import sqlite3

from agent import run_agent
from memory import initialize, save_turn, recent_turns, clear_session, build_prompt


def main():
    try:
        initialize()
    except (OSError, sqlite3.Error) as error:
        print("Cannot open chat storage. Check backend/chat_data.", type(error).__name__)
        return

    session = "default"
    print("Welcome to EduPilot AI | Local session: default")
    print("Commands: /session name, /history, /clear, exit")
    print("Questions and replies are saved locally. Up to four prior turns go to Gemini.")

    while True:
        try:
            question = input(f"\nYou [{session}]: ").strip()
            if not question:
                print("Please enter a question.")
                continue
            if question.lower() in ("exit", "quit"):
                break
            if question.startswith("/"):
                if question == "/history":
                    history = recent_turns(session)
                    if not history:
                        print("No saved turns.")
                    for turn in history:
                        print("You:", turn["user"])
                        print("EduPilot AI:", turn["assistant"])
                elif question == "/clear":
                    if input("Delete all turns in this session? Type YES: ").strip() == "YES":
                        clear_session(session)
                        print("Session cleared.")
                    else:
                        print("Cancelled.")
                elif re.fullmatch(r"/session [a-zA-Z0-9_-]{1,40}", question):
                    session = question.split()[1]
                    print("Active session:", session)
                else:
                    print("Use /session name, /history or /clear. Use letters, digits, _ or -.")
                continue

            history = recent_turns(session)
            answer = run_agent(build_prompt(question, history))
            if not answer or not answer.strip():
                print("No response received.")
                continue
            print("\nEduPilot AI:", answer)
            try:
                save_turn(session, question, answer)
            except sqlite3.Error as error:
                print("Reply displayed but not saved.", type(error).__name__)

        except (KeyboardInterrupt, EOFError):
            break
        except sqlite3.Error as error:
            print("Chat storage error:", type(error).__name__)
        except Exception as error:
            print("Could not complete the request:", type(error).__name__)
    print("\nEduPilot AI: Goodbye!")


if __name__ == "__main__":
    main()
