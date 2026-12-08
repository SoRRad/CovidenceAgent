"""Launch Covidence in persistent Microsoft Edge."""

from utils.browser import close_covidence, get_covidence_page


def main() -> None:
    page = get_covidence_page()
    print("Covidence is open:", page.url)
    input("Press Enter to exit Edge...")
    close_covidence()


if __name__ == "__main__":
    main()
