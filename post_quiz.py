import json
import os
import urllib.request

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
API_BASE = f"https://api.telegram.org/bot{BOT_TOKEN}"

LABELS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]


def telegram_post(method: str, payload: dict) -> dict:
    url = f"{API_BASE}/{method}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        result = json.loads(resp.read().decode("utf-8"))
        if not result.get("ok"):
            raise RuntimeError(f"Telegram API error in {method}: {result}")
        return result


def main():
    with open("questions.json", "r", encoding="utf-8") as f:
        questions = json.load(f)

    with open("state.json", "r", encoding="utf-8") as f:
        state = json.load(f)

    idx = state["next_index"] % len(questions)
    q = questions[idx]

    # 1. Send the Anonymous Quiz Poll
    poll_payload = {
        "chat_id": CHAT_ID,
        "question": f"#{q['id']} · Select one answer\n{q['question']}",
        "options": [{"text": opt} for opt in q["options"]],
        "type": "quiz",
        "is_anonymous": True,
        "correct_option_ids": [q["correct_index"]],
    }
    telegram_post("sendPoll", poll_payload)

    # 2. Send the detailed answer + revision metadata inside a Telegram spoiler block
    correct_label = LABELS[q["correct_index"]]
    answer_text = (
        f"Answer #{q['id']}: {correct_label}\n"
        f"Category: {q['category']} ({q['weightage']} weightage)\n\n"
        f"{q['explanation']}\n\n"
        f"Revise if wrong: {q['revision_note']}\n"
        f"Docs: {q['reference_url']}"
    )
    msg_payload = {
        "chat_id": CHAT_ID,
        "text": answer_text,
        "entities": [
            {
                "type": "spoiler",
                "offset": 0,
                "length": len(answer_text.encode("utf-16-le")) // 2,
            }
        ],
    }
    telegram_post("sendMessage", msg_payload)

    # 3. Advance the pointer and save state
    state["next_index"] = (idx + 1) % len(questions)
    with open("state.json", "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
        f.write("\n")

    print(f"Posted question #{q['id']} successfully. Next index: {state['next_index']}")


if __name__ == "__main__":
    main()
