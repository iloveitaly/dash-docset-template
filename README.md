# Dash Docset Generator

This repository contains a template for generating macOS [Dash](https://kapeli.com/dash) docsets.

## Features

- **Automated Structure:** Generates the `.docset` bundle with correct internal paths.
- **SQLite Indexing:** Includes a Python script to parse HTML and build the `docSet.dsidx` index.
- **Modern Python:** Uses Python 3, `BeautifulSoup4` via [uv](https://github.com/astral-sh/uv).
- **Easy Build:** Includes a `Justfile` for one-command builds.
- **GitHub Integration:** Built-in recipes for repository metadata sync and branch protection.

## Getting Started

1.  **Generate your project:**
    ```bash
    uv tool run copier copy gh:iloveitaly/dash-docset-template my-docset-generator
    ```

2.  **Configure:**
    Edit `metadata.json` to set your docset's name, identifier, and description.

3.  **Setup Environment:**
    Ensure you have [mise](https://mise.jdx.dev/) installed, then run:
    ```bash
    cd my-docset-generator
    just setup
    ```

4.  **Add your documentation:**
    Place your HTML documentation in the `source/` directory.

5.  **Customize the Generator:**
    Edit `scripts/generate_docset.py` to define how your HTML should be parsed.
    *   **Cleanup:** Update `cleanup_html_files()` to remove headers/footers.
    *   **Indexing:** Update `build_index()` to extract entries (Classes, Functions) correctly.
    
    > **Tip:** Open `prompt.md` in the generated project. You can paste its content into an LLM (ChatGPT, Claude, Gemini) along with a snippet of your HTML to automatically generate the parsing code.

6.  **Build the docset:**
    ```bash
    just build
    ```

7.  **Add to Dash:**
    Open the generated `.docset` folder in Dash.

## GitHub Setup (Optional)

If you are hosting on GitHub, you can set repository permissions and create branch protection rules:
```bash
just github_setup
```
