# Architecture

ListingWriter is a small Gradio app with a deliberate one-way dependency flow:

```
app.py  ->  theme.py
   |
   v
handlers.py  ->  listing.py  ->  text_utils.py
   |
   v
llm.py  ->  prompts.py, config.py
```

## Modules

- `app.py` builds the Gradio page (`build_demo`) and launches it.
- `handlers.py` contains the event handlers used by the page. It converts
  domain errors into `gr.Error` messages.
- `listing.py` validates the form, builds the details block and can generate
  every post type. It does not import Gradio, so it is easy to test.
- `llm.py` is the only module that talks to Ollama.
- `prompts.py` holds the system rules and per-task instructions.
- `config.py` holds runtime settings and the options shown in dropdowns.
- `text_utils.py` has pure helpers for prices and text cleanup.
- `theme.py`, `examples.py` hold presentation data.

## Design rules

1. Pure logic must not import Gradio or Ollama.
2. Every new behaviour gets a unit test under `tests/`.
3. The model is never trusted: prompts forbid invented details and the output
   is cleaned before display.
