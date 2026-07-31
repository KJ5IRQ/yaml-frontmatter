# yaml-frontmatter

A dependency-free, read-only CLI for extracting simple `key: value` front matter from Markdown.

Requires Python 3.11 or later.

```sh
python3 -m pip install .
yaml-frontmatter README.md
yaml-frontmatter README.md --format json
```

Front matter must begin on the first line with `---` and end with another `---`. Duplicate keys and malformed lines return exit code `2`; successful extraction returns `0`. The command accepts `-` for standard input and never modifies the source document.
