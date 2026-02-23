# Dash Docset Template

A [copier](https://copier.readthedocs.io/) compatible template for creating macOS [Dash](https://kapeli.com/dash) docsets.

## Features

- **Automated Structure:** Generates the `.docset` bundle with correct internal paths.
- **SQLite Indexing:** Includes a Python script to parse HTML and build the `docSet.dsidx` index.
- **Modern Python:** Uses Python 3, `BeautifulSoup4` via [uv](https://github.com/astral-sh/uv).
- **Easy Build:** Includes a `Justfile` for one-command builds.
- **AI-Ready:** Ships with a `prompt.md` to help you guide LLMs in writing the extraction logic.

## Usage

1.  **Install Prerequisites:**
    Ensure you have [mise](https://mise.jdx.dev/) installed.

2.  **Generate your project:**
    ```bash
    uv tool run copier copy gh:iloveitaly/dash-docset-template my-docset-generator
    ```

3.  **Setup Environment:**
    ```bash
    cd my-docset-generator
    mise install
    ```

4.  **Add your documentation:**
    Place your HTML documentation in the `source/` directory.

5.  **Customize the Generator:**
    Edit `scripts/generate_docset.py` to define how your HTML should be parsed.
    *   **Cleanup:** Update `cleanup_html_files()` to remove headers/footers.
    *   **Indexing:** Update `build_index()` to extract entries (Classes, Functions) correctly.
    
    > **Tip:** Open `prompt.md` in the generated project. You can paste its content into an LLM (ChatGPT, Claude, Gemini) along with a snippet of your HTML to automatically generate the parsing code.

6.  **GitHub Setup (Optional):**
    If you are hosting on GitHub, you can set repository permissions and create branch protection rules:
    ```bash
    just github_setup
    ```

7.  **Build the docset:**
    ```bash
    just build
    ```

8.  **Add to Dash:**
    Open the generated `.docset` folder in Dash.




## Customization

The core logic resides in `scripts/generate_docset.py`. You will likely need to modify the `build_index` function to correctly parse your documentation's specific HTML structure and assign appropriate Dash types (e.g., Class, Function, Method).

Refer to the [Dash Docset Documentation](https://kapeli.com/docsets) for more details on supported entry types.
