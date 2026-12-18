# Day 5: Automated Backup & Log-Rotation Script

`backup_rotate.sh` scans a log directory for `ERROR` lines, compresses the logs into a timestamped `.tar.gz` archive, and deletes older backups beyond a retention limit.

## Usage

```bash
./week01/day05/backup_rotate.sh [SOURCE_DIR] [BACKUP_DIR] [KEEP_COUNT]
```

### Arguments

| Position | Name | Default | Description |
| :--- | :--- | :--- | :--- |
| `$1` | `SOURCE_DIR` | `week01/day05/sample_logs` | Directory containing `*.log` files to scan and archive |
| `$2` | `BACKUP_DIR` | `week01/day05/backups` | Destination directory for `.tar.gz` backups |
| `$3` | `KEEP_COUNT` | `5` | Number of newest `logs_backup_*.tar.gz` archives to keep |

### Quick Test

```bash
chmod +x week01/day05/backup_rotate.sh
./week01/day05/backup_rotate.sh week01/day05/sample_logs week01/day05/backups 2
```

## Cron Schedule (Daily at 02:00 AM)

Registered via `crontab -e` and verified with `crontab -l`:

```cron
0 2 * * * /mnt/c/Users/91903/ai-engineer-journey/week01/day05/backup_rotate.sh /mnt/c/Users/91903/ai-engineer-journey/week01/day05/sample_logs /mnt/c/Users/91903/ai-engineer-journey/week01/day05/backups 5 >> /tmp/backup_rotate.log 2>&1
```

Stdout and stderr (`2>&1`) are appended to `/tmp/backup_rotate.log` for troubleshooting.
