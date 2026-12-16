# excalidraw/ - rendering Excalidraw diagrams to PNG/SVG for the answer .md files
Tooling lives in /home/claude/exc_render (node_modules + 14 MB bundle, NOT copied to the device). This folder keeps the sources.
Rebuild if /home/claude/exc_render is gone:
  mkdir -p /home/claude/exc_render/src && cd /home/claude/exc_render && npm init -y && npm i @excalidraw/excalidraw react react-dom esbuild
  cp entry.jsx index.html -> src/ ; npx esbuild src/entry.jsx --bundle --outfile=src/bundle.js --format=iife --loader:.woff2=dataurl --loader:.woff=dataurl --loader:.ttf=dataurl --define:process.env.NODE_ENV='"production"' --define:import.meta.env='{}'
Author a diagram in Python with scripts/excalidraw_lib.py (Flow class -> .excalidraw JSON), then:
  python3 /home/claude/exc_render/render.py file.excalidraw --out DIR      (writes DIR/file.svg and DIR/file.png via headless Chrome)
Convention: sources in excalidraw/src/<name>.excalidraw ; PNG copied to images/<name>.png ; embedded in md as ![..](../images/<name>.png).
The .excalidraw files can be opened and edited at excalidraw.com or in Obsidian's Excalidraw plugin.
