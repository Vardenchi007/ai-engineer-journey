#!/usr/bin/env bash
set -euo pipefail

SOURCE_DIR="${1:-week01/day05/sample_logs}"
BACKUP_DIR="${2:-week01/day05/backups}"
KEEP_COUNT="${3:-5}"

TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
ARCHIVE_NAME="logs_backup_${TIMESTAMP}.tar.gz"

mkdir -p "$BACKUP_DIR"

# 1. Summarize ERROR count across logs using grep and awk
ERROR_COUNT="$(grep -h -c "ERROR" "$SOURCE_DIR"/*.log 2>/dev/null | awk '{s+=$1} END {print s+0}' || true)"
echo "[$TIMESTAMP] Found $ERROR_COUNT ERROR line(s) in $SOURCE_DIR"

# 2. Create compressed backup archive
tar -czf "${BACKUP_DIR}/${ARCHIVE_NAME}" -C "$SOURCE_DIR" .
echo "[$TIMESTAMP] Created backup: ${BACKUP_DIR}/${ARCHIVE_NAME}"

# 3. Rotate old backups: keep only newest KEEP_COUNT archives
OLD_BACKUPS="$(ls -1t "$BACKUP_DIR"/logs_backup_*.tar.gz 2>/dev/null | tail -n +$((KEEP_COUNT + 1)) || true)"
if [[ -n "$OLD_BACKUPS" ]]; then
    echo "$OLD_BACKUPS" | xargs rm -f
    echo "[$TIMESTAMP] Rotated old backups (kept latest $KEEP_COUNT)."
else
    echo "[$TIMESTAMP] No rotation needed (within limit of $KEEP_COUNT)."
fi
