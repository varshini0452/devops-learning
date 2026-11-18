
#!/bin/bash

LOG_FILE="$HOME/cron1.log"

echo "$(date '+%d-%m-%Y %H:%M:%S' ) - Successfully executed Cron1 job"  >> "$LOG_FILE"
