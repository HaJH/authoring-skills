# Marp Syntax & Pitfalls Reference

## Frontmatter

```markdown
---
marp: true
theme: default
paginate: true
style: |
  /* CSS here */
---
```

Build: `marp presentation.md --allow-local-files --html`

## Custom Slide Size (Vertical / Portrait)

Marp only ships `16:9` (1280x720) and `4:3` (960x720). Inline CSS `width`/`height` on `section` does **not** change the actual slide dimensions — you must define a custom size in a **theme file** using the `@size` comment directive.

### 1. Create a theme CSS file

```css
/* @theme my-vertical */
/* @size vertical 1080px 1920px */

section {
  /* all your styles here */
}
```

- `@theme <name>` — registers the theme name (required, must be the first comment)
- `@size <name> <width> <height>` — defines a named size you can reference in frontmatter

### 2. Reference in frontmatter

```markdown
---
marp: true
theme: my-vertical
size: vertical
paginate: true
---
```

### 3. Build with `--theme` flag

```bash
marp presentation.md --theme my-vertical.css --allow-local-files --html
```

### Common vertical sizes

| Name | Dimensions | Use case |
| ---- | --------- | -------- |
| `vertical` | 1080px 1920px | FHD monitor in portrait mode |
| `a4` | 794px 1123px | A4 paper ratio |
| `tablet` | 810px 1080px | Tablet portrait |

Multiple sizes can be defined in one theme file — add multiple `@size` lines.

## Slide Syntax

```markdown
---                             ← slide separator
<!-- _class: lead -->           ← centered title slide
<!-- _class: small -->          ← custom class for dense content
<!-- header: "Section Name" --> ← persistent section indicator
```

### Section Navigation

```markdown
<!-- header: "Workflow" -->
# Slide in Workflow section
---
<!-- _class: lead -->
<!-- header: "" -->             ← clear header for divider
# New Section Title
---
<!-- header: "New Section" -->
# First slide in new section
```

CSS: `section.lead header { display: none; }`

### Multi-Column

```html
<div class="cols">
<div>

Left column (blank lines around markdown required)

</div>
<div>

Right column

</div>
</div>
```

CSS: `.cols { display: flex; gap: 1.5em; align-items: flex-start; }`

### Images

```markdown
![w:480](./path/to/image.svg)       ← width constraint
![h:420](./path/to/image.svg)       ← height constraint
![w:480 h:380](./path/to/image.svg) ← both
```

## Mermaid Diagrams

Marp doesn't render Mermaid natively. Pre-render to SVG:

```bash
npx @mermaid-js/mermaid-cli -i input.mmd -o output.svg -t dark -b transparent
```

Store `.mmd` sources in `diagrams/`, reference SVGs in slides.

| Type | Syntax | Use Case |
|------|--------|----------|
| Architecture | `graph TB` | System overview, dependencies |
| Sequence | `sequenceDiagram` | API flows, interactions |
| Flowchart | `flowchart TD` | Pipelines, decisions |
| Class | `classDiagram` | Interface design, models |

## Known Pitfalls

### Code block language hint (CRITICAL)

` ```markdown ` causes Marp to render markdown syntax → black text on dark bg. Always use ` ```text `.

### Font inheritance

`section * { font-family: inherit; }` does NOT apply to `code`/`pre code`. Set explicitly:

```css
code { font-family: 'JetBrains Mono', Pretendard, monospace; }
pre code { font-family: 'JetBrains Mono', Pretendard, monospace; }
```

### Content overflow

Fixed slide aspect ratio — overflow is silently cut off.
- `<!-- _class: small -->` with reduced font sizes
- Split into multiple slides
- `<div style="font-size:0.85em; line-height:1.5;">` for fine control

### Bold markers in headings

`## **"text"**` may show raw `**`. Headings are already bold. For color:

```html
<h2 style="color: #CF8E6D;">Colored heading</h2>
```

### Table sizing

Tables overflow easily. Define `.small` class:

```css
section.small table { font-size: 0.6em; }
```

### CJK monospace alignment

CJK characters have variable width in monospace. Use tables instead of code blocks for aligned Korean content.

### Markdown inside HTML

Requires blank lines around markdown content inside HTML divs.
