import os
from dotenv import load_dotenv
from google import genai


def generate_response(client, prompt):
    """Generate response from Gemini API."""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


def main():
    try:
        # -----------------------------
        # Load Environment Variables
        # -----------------------------
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. Please add it to your .env file."
            )

        # -----------------------------
        # Configure Gemini
        # -----------------------------
        client = genai.Client(api_key=api_key)

        # -----------------------------
        # Read Meeting Notes
        # -----------------------------
        base_dir = os.path.dirname(os.path.dirname(__file__))

        file_path = os.path.join(base_dir, "data", "sample_notes.txt")

        if not os.path.exists(file_path):
            raise FileNotFoundError("sample_notes.txt not found.")

        with open(file_path, "r", encoding="utf-8") as file:
            notes = file.read()

        # -----------------------------
        # Create Output Folder
        # -----------------------------
        outputs_dir = os.path.join(base_dir, "outputs")
        os.makedirs(outputs_dir, exist_ok=True)

        # ==================================================
        # STEP 4 : MEETING SUMMARY
        # ==================================================

        summary_prompt = f"""
You are an AI meeting assistant.

Create a professional executive summary of the following meeting notes.

Requirements:
- Use concise bullet points.
- Highlight key decisions.
- Mention important discussions.
- Keep the summary professional and easy to read.

Meeting Notes:

{notes}
"""

        summary = generate_response(client, summary_prompt)

        # ==================================================
        # STEP 5 : ACTION ITEMS
        # ==================================================

        action_prompt = f"""
Extract only actionable tasks from the following meeting notes.

Requirements:
- Ignore general discussion.
- Include only tasks that require action.
- Present them as a numbered list.

Meeting Notes:

{notes}
"""

        action_items = generate_response(client, action_prompt)

        # ==================================================
        # STEP 6 : DEADLINES
        # ==================================================

        deadline_prompt = f"""
Extract every deadline mentioned in the meeting notes.

Requirements:
- Return only the dates.
- Do not include explanations.
- Use a bullet list.

Meeting Notes:

{notes}
"""

        deadlines = generate_response(client, deadline_prompt)

        # ==================================================
        # STEP 7 : TASK OWNERS
        # ==================================================

        owners_prompt = f"""
Identify every task owner and map each task to the responsible person.

Requirements:
- Display the person's name.
- List all assigned tasks.
- If no owner is mentioned, write "Not Assigned".

Meeting Notes:

{notes}
"""

        owners = generate_response(client, owners_prompt)

        # ==================================================
        # STEP 9 : SAVE OUTPUTS
        # ==================================================

        with open(os.path.join(outputs_dir, "summary.txt"), "w", encoding="utf-8") as file:
            file.write(summary)

        with open(os.path.join(outputs_dir, "action_items.txt"), "w", encoding="utf-8") as file:
            file.write(action_items)

        with open(os.path.join(outputs_dir, "deadlines.txt"), "w", encoding="utf-8") as file:
            file.write(deadlines)

        with open(os.path.join(outputs_dir, "owners.txt"), "w", encoding="utf-8") as file:
            file.write(owners)

        # ==================================================
        # STEP 8 : DISPLAY RESULTS
        # ==================================================

        print("\n" + "=" * 70)
        print("          AI MEETING NOTES ANALYSIS")
        print("=" * 70)

        print("\n📌 MEETING SUMMARY")
        print("-" * 70)
        print(summary)

        print("\n📋 ACTION ITEMS")
        print("-" * 70)
        print(action_items)

        print("\n📅 DEADLINES")
        print("-" * 70)
        print(deadlines)

        print("\n👤 TASK OWNERS")
        print("-" * 70)
        print(owners)

        print("\n" + "=" * 70)
        print("✅ RESULTS SAVED SUCCESSFULLY")
        print("=" * 70)
        print("📄 summary.txt")
        print("📄 action_items.txt")
        print("📄 deadlines.txt")
        print("📄 owners.txt")
        print(f"\n📁 Location: {outputs_dir}")
        print("=" * 70)

    # ==================================================
    # STEP 11 : ERROR HANDLING
    # ==================================================

    except FileNotFoundError as e:
        print(f"\n❌ File Error: {e}")

    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")

    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")


if __name__ == "__main__":
    main()