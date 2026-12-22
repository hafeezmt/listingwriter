"""Command line interface for ListingWriter."""

import argparse

from config import LANGUAGES, TONES
from listing import POST_TYPES, ListingInputError, build_details, write_posts
from llm import OllamaUnavailable, ask


def build_parser():
    parser = argparse.ArgumentParser(
        prog="listingwriter",
        description="Write property posts from the terminal.",
    )
    parser.add_argument("--location", required=True)
    parser.add_argument("--price", required=True)
    parser.add_argument("--type", dest="prop_type", default="Flat / Apartment")
    parser.add_argument("--bedrooms", type=int, default=0)
    parser.add_argument("--bathrooms", type=int, default=0)
    parser.add_argument("--features", default="")
    parser.add_argument("--tone", choices=TONES, default="Professional")
    parser.add_argument("--language", choices=LANGUAGES, default="English")
    parser.add_argument(
        "--task", choices=["all", *POST_TYPES], default="all"
    )
    return parser


def run(args, ask_fn=ask):
    details = build_details(
        args.prop_type, args.location, args.price, args.bedrooms,
        args.bathrooms, args.features, args.tone, "", "",
    )
    if args.task == "all":
        return write_posts(
            details, args.language,
            lambda task, text, language: ask_fn(task, text, language, args.tone),
        )
    return {
        args.task: ask_fn(args.task, details, args.language, args.tone)
    }


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        posts = run(args)
        for task, text in posts.items():
            print(f"=== {task} ===")
            print(text)
            print()
    except ListingInputError as e:
        raise SystemExit(f"error: {e}")
    except OllamaUnavailable as e:
        raise SystemExit(f"could not reach Ollama: {e}")


if __name__ == "__main__":
    main()
