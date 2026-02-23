default: build

build:
    uv run scripts/generate_docset.py

install:
    @echo "Checking for uv..."
    @which uv > /dev/null || (echo "Please install uv: https://github.com/astral-sh/uv" && exit 1)
    @echo "uv is installed. Dependencies will be handled automatically."

clean:
    rm -rf *.docset
