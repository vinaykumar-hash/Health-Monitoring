import sys

path = "frontend/src/app/globals.css"
with open(path, "w", encoding="utf-8") as f:
    f.write('''@import "tailwindcss";

:root {
  --background: #ffffff;
  --foreground: #171717;
}

@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --font-sans: var(--font-fustat);
}

@media (prefers-color-scheme: dark) {
  :root {
    --background: #0a0a0a;
    --foreground: #ededed;
  }
}

body {
  background: var(--background);
  color: var(--foreground);
  font-family: var(--font-fustat), Arial, Helvetica, sans-serif;
}
''')
print("Fixed globals.css")
