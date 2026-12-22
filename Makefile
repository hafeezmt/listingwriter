.PHONY: install run test lint format coverage clean

install:
	python3 -m venv venv
	. venv/bin/activate && pip install -r requirements.txt

run:
	python3 app.py

test:
	python3 -m unittest discover -s tests -v

lint:
	python3 -m py_compile *.py tests/*.py

format:
	python3 -m ruff format .

clean:
	rm -rf __pycache__ tests/__pycache__ .gradio
