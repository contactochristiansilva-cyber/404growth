cd /home/claude/amancio/cine
rm -f r2s/*.exr r2m/*.png
python3 esc2.py set 0 84 83 8 > s.log 2>&1
python3 esc2.py movil 40 84 80 10 > m.log 2>&1
echo FIN $(ls r2s/*.exr | wc -l) $(ls r2m/*.png | wc -l)
