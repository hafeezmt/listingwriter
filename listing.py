"""Core listing logic, kept separate from the Gradio UI."""

from text_utils import fix_price

POST_TYPES = ("full", "whatsapp", "instagram")


class ListingInputError(ValueError):
    """Raised when the property form is missing required values."""


def build_details(prop_type, location, price, bedrooms, bathrooms,
                  features, tone, agent_name, phone):
    """Turn the form fields into the property details block sent to the model."""
    if not location or not price:
        raise ListingInputError(
            "Please fill in at least the location and the price."
        )

    contact = " - ".join([x for x in [agent_name, phone] if x]) or "Not provided"
    return (
        f"Property type: {prop_type}\n"
        f"Location: {location}\n"
        f"Price: {fix_price(price)}\n"
        f"Bedrooms: {int(bedrooms or 0)}\n"
        f"Bathrooms: {int(bathrooms or 0)}\n"
        f"Features: {features or 'Not given'}\n"
        f"Tone: {tone}\n"
        f"Contact: {contact}\n"
    )


def write_posts(details, language, ask_fn):
    """Generate every post type, returning a mapping of task to text."""
    return {task: ask_fn(task, details, language) for task in POST_TYPES}
