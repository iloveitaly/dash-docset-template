# Implementing a New Dash Docset

You are tasked with implementing a new Dash docset generator using this template. Follow these steps carefully:

## 1. Research the Documentation Structure
Before writing any code, examine the HTML files you intend to index:
- Identify the main index file (e.g., `index.html`, `contents.html`).
- Look for patterns in how different types of entries (Classes, Functions, Constants) are marked up in the HTML (e.g., specific CSS classes, header levels, or URL structures).

## 2. Populate the `source/` Directory
Copy the raw HTML documentation files into the `source/` directory. Ensure the internal links between these files are preserved.

## 3. Customize `scripts/generate_docset.py`
The most critical part is the `build_index()` function and the `cleanup_html_files()` function in `scripts/generate_docset.py`.

### Clean Up HTML
Modify `cleanup_html_files()` to remove irrelevant elements like headers, footers, sidebars, and navigation bars. This makes the documentation cleaner and easier to read in Dash.
- Use `soup.find_all(...)` to locate elements by tag or class.
- Use `tag.decompose()` to remove them.

### Build the Index
In `build_index()`, you need to:
- **Identify Entry Points:** Modify the `BeautifulSoup` selectors to find the specific elements that represent API entries.
- **Assign Types:** Map your documentation elements to [Dash-supported types](https://kapeli.com/docsets#supportedentrytypes) (e.g., `Class`, `Method`, `Function`, `Property`, `Variable`).
- **Handle Paths:** Ensure the `path` stored in the database is relative to the `Documents/` folder and includes any necessary anchors (`#`).

### Tip: Generate Logic with LLM
Instead of manually writing the selectors, copy a small snippet of your HTML documentation into your LLM prompt and ask it to generate the logic for you:

> "Here is a snippet of my HTML documentation (paste HTML here). Write a Python function using BeautifulSoup4 to remove the header, footer, and sidebar navigation. Then, extract all function names and their href links, mapping them to the Dash type 'Function'. The output should be a list of tuples: (name, type, path)."

### Example Customization:
```python
# Inside cleanup_html_files()
for tag in soup.find_all(['header', 'footer', 'nav', 'aside']):
    tag.decompose()

# Inside build_index()
for heading in soup.find_all(['h2', 'h3'], class_='api-entry'):
    name = heading.text.strip()

    link = heading.find('a', href=True)
    if link:
        path = link['href']
        # Determine type based on class or context
        entry_type = 'Method' if 'method' in heading['class'] else 'Class'
        cur.execute('INSERT OR IGNORE INTO searchIndex(name, type, path) VALUES (?,?,?)', 
                    (name, entry_type, path))
```

## 4. Handle Static Assets
If the docset needs a custom icon, place `icon.png` (16x16), `icon@2x.png` (32x32), and `icon@3x.png` (48x48) in the `static/` directory. These will be automatically copied to the docset bundle.

## 5. Build and Validate
1. Run `just build` to generate the `.docset` bundle.
2. Inspect the `docSet.dsidx` file using a SQLite browser to verify the entries.
3. Open the `.docset` in Dash to ensure links work and the search functionality is correct.
   - **Tip:** On macOS, you can run `just preview` to automatically open the generated docset in Dash.

## 6. Distribution
To share your docset with others, you should package it and optionally provide an XML feed for updates.

### Package the Docset
Run `just dist` to create a compressed `.tgz` file of your docset. This is the standard format for Dash docsets.

### XML Feed (Optional but Recommended)
An XML feed allows Dash to automatically update the docset when you release new versions. Create an XML file (e.g., `mydocset.xml`) with the following structure:

```xml
<entry>
  <version>1.0.0</version>
  <url>https://your-domain.com/mydocset.tgz</url>
</entry>
```

Users can then subscribe to your docset in Dash using a URL scheme like: `dash-feed://https%3A%2F%2Fyour-domain.com%2Fmydocset.xml`.

### Contributing to Dash
If your docset is for a widely-used library, consider contributing it to the [Dash-User-Contributions](https://github.com/Kapeli/Dash-User-Contributions) repository to make it available to all Dash users.

## 7. Iterative Improvement
Documentation often has edge cases. If some entries are missing or have incorrect types, refine the parsing logic in `scripts/generate_docset.py` and rebuild.
