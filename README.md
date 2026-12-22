# ListingWriter

AI listing writer for Nigerian real estate agents. Type the property details once and get:

- a full property listing
- a short WhatsApp broadcast message
- an Instagram caption with hashtags

Languages: English, Nigerian Pidgin, Hausa (beta), Yoruba (beta) and
Igbo (beta).

Built for the Hacktoberfest Open-Source AI Challenge (Side Hustle theme).

## Why open-source AI

- **No per-use cost.** It runs on the agent's own computer with Ollama and Gemma, so there is no API bill that grows with every listing.
- **Private.** Property and client details never leave the device.
- **Works with weak internet.** After setup, writing needs no connection.

## Run it

1. Install Ollama: https://ollama.com/download
2. Start Ollama and download the model:

        ollama serve
        ollama pull gemma4:e2b-it-qat

3. In a second terminal, install and start the app:

        python3 -m venv venv
        source venv/bin/activate
        pip install -r requirements.txt
        python app.py

4. Open http://127.0.0.1:7860

A computer with 8 GB RAM is enough for gemma4:e2b-it-qat. For better writing, change `MODEL` in `app.py` to `gemma3:4b` if your computer has more memory.

## Configuration

Settings live in `config.py` and can be overridden with environment variables:

| Variable | Default | What it does |
| --- | --- | --- |
| `LISTINGWRITER_MODEL` | `gemma4:e2b-it-qat` | Ollama model to use |
| `LISTINGWRITER_TEMPERATURE` | `0.6` | Sampling temperature |
| `LISTINGWRITER_REPEAT_PENALTY` | `1.15` | Penalty for repeated text |

For example:

    LISTINGWRITER_MODEL=gemma3:4b python app.py

## Project layout

| File | Purpose |
| --- | --- |
| `app.py` | Gradio page layout and entrypoint |
| `handlers.py` | Button and form event handlers |
| `listing.py` | Form validation and listing generation logic |
| `llm.py` | Ollama chat wrapper |
| `prompts.py` | System and task prompts |
| `config.py` | Runtime settings and dropdown options |
| `examples.py` | Prefilled example rows |
| `theme.py` | Gradio theme and custom CSS |
| `text_utils.py` | Price and text cleanup helpers |
| `tests/` | Unit tests (standard library `unittest`) |

## Using the app

The page has three steps: fill in the property details, choose a tone and
language, then read the three posts on the right. Example buttons fill the
form with sample data, and each output box has a copy button.

## Command line

Generate posts without opening the browser:

    python cli.py --location "Pantami, Gombe" --price 1.5m \
        --type "Flat / Apartment" --bedrooms 3 --bathrooms 2 \
        --features "borehole, 24hr light" --language Hausa --tone Friendly

Use `--task full`, `--task whatsapp` or `--task instagram` for a single post.
Without `--task`, all three are written.

## Errors and retries

Model calls retry twice with a short backoff before failing. When Ollama is
not running, the app shows a message telling you to start `ollama serve`.
At startup it also warns if the configured model has not been pulled.

## History and export

Each generated set of posts is saved to `~/.listingwriter/history.json`
(newest 50 entries). The "Recent listings" panel shows the latest entries,
and the download button saves the current posts as a markdown file.

## Development

Install the app dependencies, then run the tests:

    make install
    make test

`make run` starts the app and `make lint` byte-compiles every module. The unit
tests use only the standard library, so they also run with plain
`python3 -m unittest discover -s tests`.

## Pricing idea

- Free: 5 listings per month
- Agent: 5,000 naira per month, unlimited listings
- Agency: 15,000 naira per month for up to 5 agents

## Known limits

- Pidgin and Hausa come from a small model and can contain mistakes. Always read a post before sharing it.
- Writing is slow on computers without a GPU.

## Roadmap

- Better Hausa and Yoruba
- Listing history
- Export posts as images

## License

MIT
