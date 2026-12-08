"""Locate and highlight each screening button without clicking."""

from utils.browser import close_covidence, get_covidence_page
from utils.extraction import get_first_study_card
from utils.selectors import get_decision_button


def main() -> None:
    page = get_covidence_page()
    card = get_first_study_card(page)

    for decision in ("No", "Maybe", "Yes"):
        button = get_decision_button(card, decision)
        if button.count():
            button.evaluate("(el) => el.style.outline = '4px solid red'")
            print("Found button:", decision)
        else:
            print("Found button:", "NOT FOUND", "-", decision)

    input("Press Enter to exit Edge...")
    close_covidence()


if __name__ == "__main__":
    main()
