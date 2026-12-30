#!/bin/bash
for i in "$@"; do echo "### $i $(date +%T)"; python3 /tmp/pr/rio.py $i 2>&1 | grep -vE "ffmpeg: this|^prendo|housekeeping|Auto pack"; done; echo FINITO
