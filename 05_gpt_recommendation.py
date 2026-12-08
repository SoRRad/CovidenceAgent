"""Ask an OpenAI model for a Covidence screening recommendation."""

import sys

from utils.recommendation import get_recommendation


def main() -> None:
    print("Enter the title and abstract, or leave abstract blank.")
    title = input("title: ").strip()
    abstract = input("abstract: ").strip()
    try:
        print(get_recommendation(title, abstract))
    except Exception as exc:
        print(f"Recommendation failed: {exc}", file=sys.stderr)


if __name__ == "__main__":
    main()
