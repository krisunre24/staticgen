# Loom

A static site generator, built from scratch in Python, that turns a directory of Markdown files into a fast, dependency-free HTML site — no Hugo, no Jekyll, no JavaScript build step.

## What is this?

Point Loom at a `content/` directory full of Markdown files and a `template.html`, and it recursively walks every file, parses the Markdown into a tree of HTML nodes by hand (no external Markdown library), and writes out a matching directory of static HTML pages, ready to serve or deploy to GitHub Pages.

## Why I built it

I wanted to actually understand what tools like Hugo and Jekyll are doing under the hood instead of treating them as a black box I copy config into. So I built the whole pipeline myself: a tokenizer for inline Markdown (bold, italic, links, images, code), a block-level parser for headings, lists, quotes, and code fences, and a recursive HTML tree that renders itself back out to a string. Watching a plain-text `.md` file turn into a real, styled webpage — through code I wrote line by line — was a genuinely satisfying way to close the loop on "how does a static site generator actually work."

## 🚀 Quick Start

### 1. Run the local dev build

```bash
./main.sh
```

This copies everything from `static/` into `public/`, generates every page from `content/`, and starts a local server at `http://localhost:8888`.

### 2. Build for production (GitHub Pages)

```bash
./build.sh
```

This rewrites all internal links with the correct base path and outputs the site into `docs/`, ready for GitHub Pages to serve from the `main` branch.

## 📖 Usage

**Adding a new page:**

Drop a new Markdown file anywhere under `content/`, e.g. `content/blog/my-post/index.md`, starting with an `# H1` title (Loom uses this as the page `<title>`). Run `./main.sh` again and the page appears at the matching path under `public/`.

**Supported Markdown:**

- `# H1` through `###### H6` headings
- `**bold**` and `_italic_`
- `` `inline code` `` and fenced ` ``` ` code blocks
- `[links](url)` and `![images](url)`
- `- unordered` and `1. ordered` lists
- `> blockquotes`

**Run the test suite:**

```bash
./test.sh
```

64 unit tests cover the whole pipeline — inline parsing, block-type detection, node-to-HTML rendering, and page generation.
