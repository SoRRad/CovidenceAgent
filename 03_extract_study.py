"""Print fields from the first visible Covidence study card."""

from utils.browser import close_covidence, get_covidence_page
from utils.extraction import extract_study, get_first_study_card


def main() -> None:
    page = get_covidence_page()
    study = extract_study(get_first_study_card(page))

    print("Study ID:", study.study_id)
    print("Title:", study.title)
    print("Authors:", study.authors)
    print("Journal:", study.journal)
    print("Abstract:", study.abstract)

    input("Press Enter to exit Edge...")
    close_covidence()


if __name__ == "__main__":
    main()
