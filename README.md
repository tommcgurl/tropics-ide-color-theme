<p align="center">
  <img src="Tropics Theme Logo.png" alt="Tropics Theme Logo" width="256" />
</p>

# Tropics

A tropical scenery-inspired color theme for **VS Code** and **Cursor**.

Two variants inspired by real tropical landscapes:

| Variant | Inspiration | Mood |
|---------|-------------|------|
| **Tropics Light** | Sun-drenched palm canopy against a bright cyan sky | Clean, airy, energetic |
| **Tropics Dark** | Sunset silhouettes with magenta and coral horizons | Moody, warm, immersive |

## Color Palette

### Tropics Light
- **Background** — warm cloud white (`#FAF7F0`)
- **Keywords** — vibrant lime green (`#5A9E1F`)
- **Functions** — deep emerald (`#1B7340`)
- **Strings** — golden sun-kissed yellow (`#B8860B`)
- **Types** — forest green (`#1A5C4A`)
- **Comments** — sandy bark brown (`#8B7355`)
- **Accents** — sky cyan (`#3BA4C4`)

### Tropics Dark
- **Background** — midnight purple (`#1A0B16`)
- **Keywords** — sunset coral (`#FF8C61`)
- **Functions** — hot pink (`#D85A9E`)
- **Strings** — warm peach gold (`#FFD1A9`)
- **Types** — dusty lavender (`#B19CD9`)
- **Comments** — muted mauve (`#7A607E`)
- **Accents** — horizon orange (`#F28C38`)

## Language Support

Optimized for **TypeScript**, **Rust**, and **Python**, with full support for:

- Semantic highlighting (types, parameters, readonly variables)
- Rust macros, lifetimes, and `self`/`super`
- Python f-strings, magic methods, and docstrings
- TypeScript/JSX components, decorators, and generics
- Markdown, JSON, YAML, HTML, and terminal ANSI colors

## Installation

### Option 1 — Local development (recommended for testing)

```bash
npm run dev
```

That opens a new Cursor window with this theme loaded and the `samples/` folder ready for preview. Then:

1. **Command Palette** → **Preferences: Color Theme**
2. Select **Tropics Light** or **Tropics Dark**

After editing a theme JSON file, reload that window (**Developer: Reload Window**) to see changes.

For VS Code instead of Cursor: `npm run dev:code`

### Option 2 — Install from folder

Package and install the extension:

```bash
npm install -g @vscode/vsce
vsce package
cursor --install-extension tropics-theme-1.0.0.vsix
```

Or with VS Code:

```bash
code --install-extension tropics-theme-1.0.0.vsix
```

### Option 3 — Symlink for persistent local install

```bash
ln -s "$(pwd)" ~/.cursor/extensions/tropics-theme
```

Then reload Cursor and select the theme from **Preferences: Color Theme**.

## Usage

1. Open Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`)
2. Type **Color Theme**
3. Choose **Tropics Light** or **Tropics Dark**

## Recommended Settings

For the best experience with semantic highlighting:

```json
{
  "editor.semanticHighlighting.enabled": true,
  "editor.bracketPairColorization.enabled": true
}
```

## License

MIT
