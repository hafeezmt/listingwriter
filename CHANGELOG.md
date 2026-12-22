# Changelog

All notable changes to this project are documented here.

## Unreleased

## 0.2.0 - 2026-12-22

### Added
- Modular layout: listing logic, LLM calls, prompts, config and theme are
  separate modules.
- Hausa language option.
- Unit test suite and GitHub Actions workflow.
- Makefile with install, run, test and lint targets.
- Shorthand price expansion (`1.5m` becomes `₦1,500,000`).
- Local history of generated posts and markdown export.

### Changed
- Form input is validated and normalised before it reaches the model.
- Ollama failures now produce a clear error message.
