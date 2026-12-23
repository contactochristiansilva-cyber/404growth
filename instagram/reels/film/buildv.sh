npx esbuild vuelo_main.js --bundle --minify --loader:.otf=binary --outfile=b.js --log-level=warning && ls -la b.js | awk '{print $5}'
