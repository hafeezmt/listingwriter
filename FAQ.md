# FAQ

**Does it need internet?**
No, once Ollama and the model are installed. Everything runs on your computer.

**Where are my listings stored?**
Generated posts go to `~/.listingwriter/history.json` (the newest 50).
Delete that file to clear the history.

**Why is writing slow?**
A small model on a CPU takes a few seconds per post. A GPU or a smaller
`num_predict` limit helps.

**Can I use another model?**
Yes: `LISTINGWRITER_MODEL=gemma3:4b python app.py`, or change the default in
`config.py`.

**Why do Pidgin, Hausa, Yoruba or Igbo posts look off?**
Those languages come from a small model. Always read a post before sharing
it, and prefer English for anything important.

**How do I add a language?**
Add it to `LANGUAGES` in `config.py`, optionally add a note in
`prompts.py`, then run the tests.

**Why did my price change?**
Shorthand is expanded: `1.5m` becomes `₦1,500,000`. A plain amount is only
given the naira sign.

**The app says Ollama cannot be reached.**
Start it with `ollama serve`, then pull the model with
`ollama pull gemma4:e2b-it-qat`.
