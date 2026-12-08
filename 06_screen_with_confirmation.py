"""Recommend and, only after approval, screen the first study."""

import csv
from datetime import datetime
from pathlib import Path

from utils.browser import close_covidence, get_covidence_page
from utils.extraction import extract_study, get_first_study_card
from utils.recommendation import get_recommendation
from utils.selectors import get_decision_button


def parse_recommendation(output: str) -> tuple[str, str]:
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    decision = "MAYBE"
    reason = ""

    for line in lines:
        upper = line.upper()
        if upper in ("YES", "NO", "MAYBE"):
            decision = upper
        if line.lower().startswith("reason:"):
            reason = line.split(":", 1)[1].strip()

    return decision, reason


def append_log(study_id: str, title: str, decision: str, reason: str) -> Path:
    log_path = Path(__file__).resolve().parent / "screening_log.csv"
    write_header = not log_path.exists()

    with log_path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["timestamp", "study_id", "title", "decision", "reason"],
        )
        if write_header:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "study_id": study_id,
            "title": title,
            "decision": decision,
            "reason": reason,
        })

    return log_path


def main() -> None:
    page = get_covidence_page()
    study = extract_study(get_first_study_card(page))

    recommendation = get_recommendation(study.title, study.abstract)
    decision, reason = parse_recommendation(recommendation)

    print("Recommendation:")
    print(recommendation)

    answer = input("Approve? (y/n): ").strip().lower()
    if answer == "y":
        button = get_decision_button(get_first_study_card(page), decision.capitalize())
        if not button.count():
            print("Could not find the matching Covidence button.")
        else:
            button.click()
            log_path = append_log(study.study_id, study.title, decision, reason)
            print("Saved decision to:", log_path)

    input("Press Enter to exit Edge...")
    close_covidence()


if __name__ == "__main__":
    main()
