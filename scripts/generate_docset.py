#!/usr/bin/env python3
# /// script
# dependencies = [
#   "beautifulsoup4",
# ]
# ///

"""
Dash Docset Generator

This script builds a Dash-compatible docset from HTML files.
It performs the following steps:
1. Creates the standard docset directory structure.
2. Copies HTML documentation and static assets.
3. Parses the HTML to create a SQLite search index.
4. Generates the Info.plist file.

Customization:
- Update the 'parse_index' function to match your documentation's structure.
- Add more 'type' mappings (e.g., 'Class', 'Function', 'Method') as needed.
"""

import os
import sqlite3
import shutil
import plistlib
import json
from bs4 import BeautifulSoup

# Load configuration from metadata.json
with open('metadata.json', 'r') as f:
    config = json.load(f)

DOCSET_NAME = config['name']
DOC_ID = config['identifier']

DOCSET_BUNDLE = f"{DOCSET_NAME}.docset"
SOURCE_DIR = "source"
STATIC_DIR = "static"


# Paths within the docset bundle
CONTENTS_PATH = os.path.join(DOCSET_BUNDLE, "Contents")
RESOURCES_PATH = os.path.join(CONTENTS_PATH, "Resources")
DOCUMENTS_PATH = os.path.join(RESOURCES_PATH, "Documents")
DB_PATH = os.path.join(RESOURCES_PATH, "docSet.dsidx")

def setup_structure():
    """Creates the necessary directory structure for a Dash docset."""
    print(f"Creating docset structure at {DOCSET_BUNDLE}...")
    if os.path.exists(DOCSET_BUNDLE):
        shutil.rmtree(DOCSET_BUNDLE)
    
    os.makedirs(DOCUMENTS_PATH)
    
    # Copy source documentation
    if os.path.exists(SOURCE_DIR):
        for item in os.listdir(SOURCE_DIR):
            s = os.path.join(SOURCE_DIR, item)
            d = os.path.join(DOCUMENTS_PATH, item)
            if os.path.isdir(s):
                shutil.copytree(s, d)
            else:
                shutil.copy2(s, d)
    
    # Copy static assets (icon, etc.)
    if os.path.exists(STATIC_DIR):
        for item in os.listdir(STATIC_DIR):
            shutil.copy2(os.path.join(STATIC_DIR, item), DOCSET_BUNDLE)


def create_info_plist():
    """Generates the Info.plist file required by Dash."""
    print("Generating Info.plist...")
    info = {
        'CFBundleIdentifier': DOC_ID,
        'CFBundleName': DOCSET_NAME,
        'DocSetPlatformFamily': DOC_ID,
        'isDashDocset': True,
        'DashDocSetFamily': 'dashtoc',
        'isJavaScriptEnabled': True,
    }
    with open(os.path.join(CONTENTS_PATH, "Info.plist"), 'wb') as f:
        plistlib.dump(info, f)

def cleanup_html_files():
    """Iterates over HTML files and removes unwanted elements (headers, footers)."""
    print("Cleaning up HTML files...")
    for root, _, files in os.walk(DOCUMENTS_PATH):
        for file in files:
            if file.endswith(".html"):
                path = os.path.join(root, file)
                with open(path, 'r', encoding='utf-8') as f:
                    soup = BeautifulSoup(f.read(), 'html.parser')
                
                # --- CUSTOMIZE THIS SECTION ---
                # Remove unwanted elements like headers, footers, navbars
                # Example:
                # for tag in soup.find_all(['header', 'footer', 'nav']):
                #     tag.decompose()
                # for tag in soup.find_all(class_='navbar'):
                #     tag.decompose()
                # --- END CUSTOMIZATION ---
                
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(str(soup))

def build_index():
    """Parses HTML files and builds the SQLite search index."""
    print("Building search index...")
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    
    cur.execute('DROP TABLE IF EXISTS searchIndex;')
    cur.execute('CREATE TABLE searchIndex(id INTEGER PRIMARY KEY, name TEXT, type TEXT, path TEXT);')
    cur.execute('CREATE UNIQUE INDEX anchor ON searchIndex (name, type, path);')

    # --- CUSTOMIZE THIS SECTION ---
    # This example parses 'index.html' for links. 
    # You should adapt this to how your specific documentation is indexed.
    
    index_file = os.path.join(DOCUMENTS_PATH, 'index.html')
    if not os.path.exists(index_file):
        print(f"Warning: {index_file} not found. Skipping index parsing.")
        return

    with open(index_file, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # Example: Find all links and treat them as Functions
    # You can use different logic to assign types based on classes, text, or paths.
    for tag in soup.find_all('a', href=True):
        name = tag.text.strip()
        path = tag['href'].split('#')[0] # Remove anchors for simple indexing
        
        if name and path and not path.startswith('http'):
            # Types can be: Class, Function, Method, Constant, etc.
            # See https://kapeli.com/docsets#supportedentrytypes
            entry_type = 'Function' 
            
            cur.execute('INSERT OR IGNORE INTO searchIndex(name, type, path) VALUES (?,?,?)', 
                        (name, entry_type, path))
    # --- END CUSTOMIZATION ---

    conn.commit()
    conn.close()

if __name__ == "__main__":
    setup_structure()
    create_info_plist()
    cleanup_html_files()
    build_index()
    print("Done!")
