default: build

setup: install

build:
    uv run scripts/generate_docset.py

install:
    mise install

clean:
    rm -rf *.docset
