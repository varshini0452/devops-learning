
#!/bin/bash

LOG_FILE="$HOME/cron.log"

echo "$(date '+%Y-%m-%d %H:%M:%S') - Cron job executed" >> "$LOG_FILE"
