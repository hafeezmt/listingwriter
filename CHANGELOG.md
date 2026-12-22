# Changelog

All notable changes to this project are documented here.

## Unreleased

### Added
- Modular layout: listing logic, LLM calls, prompts, config and theme are
  separate modules.
- Hausa language option.
- Unit test suite and GitHub Actions workflow.
- Makefile with install, run, test and lint targets.

### Changed
- Form input is validated and normalised before it reaches the model.
- Ollama failures now produce a clear error message.
