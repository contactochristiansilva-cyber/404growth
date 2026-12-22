cd /home/claude/cine2; for r in "0 90 pA" "90 206 pB" "206 312 pC"; do set -- $r; node cap.js 810 4 vid $1 $2 $3 >> run.log 2>&1; date +%T >> run.log; done; echo FIN >> run.log
