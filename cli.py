"""Command line interface for ListingWriter."""

import argparse

from listing import ListingInputError, build_details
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
    return parser


def run(args, ask_fn=ask):
    details = build_details(
        args.prop_type, args.location, args.price, args.bedrooms,
        args.bathrooms, args.features, "Professional", "", "",
    )
    return ask_fn("full", details, "English")


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        print(run(args))
    except ListingInputError as e:
        raise SystemExit(f"error: {e}")
    except OllamaUnavailable as e:
        raise SystemExit(f"could not reach Ollama: {e}")


if __name__ == "__main__":
    main()
