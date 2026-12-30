cd /home/claude/bvl
for t in "$@"; do echo "=== $t"; timeout ${TO:-280} node test/$t.js 2>&1 | grep -v "GPU stall\|404\|agent-proxy" | cut -c1-600 | tail -${N:-14}; done
