"""Diagnostic: find visible Covidence study cards and save their fields."""

import json
from pathlib import Path

from utils.browser import close_covidence, get_covidence_page
from utils.extraction import extract_study, visible_card_locators


def main() -> None:
    page = get_covidence_page()
    cards = visible_card_locators(page)

    results = []
    print(f"Visible study cards found: {len(cards)}")

    for card in cards:
        study = extract_study(card)
        record = study.to_dict()
        results.append(record)
        print("\nStudy ID:", study.study_id)
        print("Title:", study.title)
        print("Abstract length:", len(study.abstract))

    output = Path(__file__).resolve().parent / "study_cards.json"
    output.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nSaved:", output)

    input("Press Enter to exit Edge...")
    close_covidence()


if __name__ == "__main__":
    main()
