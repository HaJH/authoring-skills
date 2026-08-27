# Vertical (Portrait) Slide Guide

Vertical slides (1080x1920) have ~2.7x the height of standard 16:9. This fundamentally changes layout, typography, and content strategy. This guide covers the differences and tuning needed.

## Quick Setup Checklist

1. Create a theme CSS file with `@size vertical 1080px 1920px`
2. Set frontmatter: `theme: <name>`, `size: vertical`
3. Build with `--theme <file>.css` flag
4. Use `build.bat`/`build.sh` to avoid retyping the theme flag

See `marp-syntax.md > Custom Slide Size` for the basic setup steps.

## Theme CSS: What Changes for Vertical

The `jetbrains-theme.md` base theme does NOT work as-is for vertical. These properties must be explicitly set:

### Must-set properties

```css
section {
  font-size: 26px;              /* explicit base — default is too small for 1920px height */
  line-height: 1.7;             /* more breathing room in tall slides */
  padding: 70px 55px 60px;      /* top/sides/bottom — generous but not wasteful */
  justify-content: flex-start;  /* content starts at top, not vertically centered */
}
```

**Why these matter:**
- Without explicit `font-size`, Marp's default looks tiny on the tall canvas
- Without `justify-content: flex-start`, content floats to the vertical center — looks wrong with partial content
- Without generous `padding`, text hugs the edges (1080px is narrower than 1280px of 16:9)

### Heading sizes (relative to 26px base)

```css
h1 { font-size: 1.65em; margin-top: 0; margin-bottom: 0.5em; }
h2 { font-size: 1.3em; margin-bottom: 0.4em; }
h3 { font-size: 1.1em; margin-bottom: 0.3em; }
```

### Code blocks — tighter than body text

```css
code {
  font-size: 0.85em;
  padding: 2px 6px;
  border-radius: 4px;
}
pre {
  border-radius: 8px;
  padding: 16px 20px !important;
  border-left: 3px solid #3574F0;   /* visual anchor for tall code blocks */
}
pre code {
  font-size: 0.8em;
  line-height: 1.55;   /* tighter than body (1.7) to fit more code */
}
```

### Tables — slightly smaller than body

```css
table th, table td {
  font-size: 0.88em;
  padding: 0.4em 0.7em;
}
```

### Small class — for dense slides

```css
section.small { font-size: 22px; }
section.small pre code { font-size: 0.78em; }
section.small table { font-size: 0.85em; }
```

### Lead slides — centered in the tall space

```css
section.lead {
  display: flex;
  flex-direction: column;
  justify-content: center;   /* override flex-start for title slides */
  align-items: center;
  text-align: center;
}
section.lead h1 { font-size: 2.5em; margin-bottom: 0.2em; }
section.lead h2 { font-size: 1.4em; color: #CF8E6D; font-weight: 400; }
section.lead h3 { font-size: 1.0em; color: #8b8e94; font-weight: 400; }
```

### Page numbers and headers

```css
section::after { font-size: 0.55em; color: #5e6060; }
header { font-size: 0.6em; color: #6C9EF8; opacity: 0.5; font-weight: 400; }
section.lead header { display: none; }
```

## Useful Custom Classes for Vertical

### Reference footer (source links at bottom)

```css
.ref { font-size: 0.72em; color: #5e6060; margin-top: 1.2em; }
.ref a { color: #5e6060; }
.ref a:hover { color: #6C9EF8; }
```

Usage: `<p class="ref">📖 <a href="...">Source</a></p>`

### Table of Contents (book-style with dot leaders)

```css
.toc-vol, .toc-sec {
  display: flex;
  align-items: baseline;
  line-height: 2.0;
}
.toc-vol {
  font-weight: 700;
  color: #6C9EF8;
  font-size: 1.05em;
  margin-top: 0.5em;
}
.toc-vol:first-child { margin-top: 0; }
.toc-sec { padding-left: 1.5em; }
.toc-dots {
  flex: 1;
  border-bottom: 1px dotted #5e6060;
  margin: 0 8px;
  min-width: 20px;
  position: relative;
  bottom: 3px;
}
.toc-pg {
  color: #CF8E6D;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.85em;
  min-width: 2em;
  text-align: right;
}
```

Usage:
```html
<div class="toc-vol">Vol 1 : Basics<span class="toc-dots"></span><span class="toc-pg">3</span></div>
<div class="toc-sec">Getting Started<span class="toc-dots"></span><span class="toc-pg">4</span></div>
```

## Content Strategy Differences

### More content per slide — but don't overdo it

Vertical slides fit ~2.5x more vertical content than 16:9. This means:
- A concept + table + blockquote takeaway can fit on one slide
- Code examples of 15-20 lines are comfortable (vs 8-10 on 16:9)
- But don't fill every slide to the brim — visual breathing room still matters

### One topic per slide still applies

The extra height is for depth on one topic, not for cramming two topics.

Good: H1 title + explanation + code example + blockquote takeaway (one topic, deep)
Bad: H1 topic A + explanation + H1 topic B + explanation (two topics, shallow)

### Columns work differently

Vertical slides are narrower (1080px vs 1280px). Two-column layouts are tighter:
- Use columns for short comparisons (2-3 items per side)
- Avoid columns for code blocks — they'll be too narrow
- Consider top/bottom stacking instead of side-by-side

### Section dividers are more impactful

The tall `lead` slide with centered text creates a strong visual break. Use it for every major section transition.

## Build Setup

### build.bat (Windows)

```batch
@echo off
setlocal

where marp >nul 2>nul
if %errorlevel% neq 0 (
    echo marp CLI not found. Install with:
    echo   npm install -g @marp-team/marp-cli
    exit /b 1
)

if "%1"=="" (
    echo Building all files...
    for %%f in (*.md) do (
        echo   %%f
        marp "%%f" --theme theme-vertical.css --allow-local-files --html --no-stdin
    )
) else (
    echo Building %1...
    marp "%1" --theme theme-vertical.css --allow-local-files --html --no-stdin
)

echo Done.
```

### build.sh (Linux/macOS)

```bash
#!/bin/bash
if ! command -v marp &>/dev/null; then
  echo "marp CLI not found. Install: npm install -g @marp-team/marp-cli"
  exit 1
fi

if [ -z "$1" ]; then
  for f in *.md; do
    echo "  $f"
    marp "$f" --theme theme-vertical.css --allow-local-files --html
  done
else
  marp "$1" --theme theme-vertical.css --allow-local-files --html
fi
```

## Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| No explicit `font-size` on `section` | Text looks tiny | Set `font-size: 26px` |
| No `justify-content: flex-start` | Content vertically centered | Add to `section` |
| Using `style:` in frontmatter | Size doesn't change (still 16:9) | Must use separate `.css` theme file with `@size` |
| Forgetting `--theme` flag | Slides render as default theme | Add to build command, use build script |
| `lead` slides not re-centering | Title stuck at top | Explicit `justify-content: center` on `.lead` |
| Columns too narrow for code | Code overflows or wraps | Stack vertically or use full-width |
