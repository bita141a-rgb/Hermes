#!/bin/bash
# Hermes Backup Script - backs up critical Hermes files to GitHub
set -e

HERMES_DIR="$HOME/.hermes"
BACKUP_DIR="/data/hermesbackup"
TIMESTAMP=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_NAME="hermes_backup_${TIMESTAMP}.tar.gz"

cd "$BACKUP_DIR"

# Create backup archive of critical Hermes files
tar -czf "$BACKUP_NAME" \
  -C "$HOME" \
  .hermes/memories/ \
  .hermes/SOUL.md \
  .hermes/config.yaml \
  .hermes/auth.json \
  .hermes/state.db \
  .hermes/kanban.db \
  .hermes/sessions/ \
  .hermes/cron/ \
  .hermes/skills/ \
  .hermes/platforms/ \
  .hermes/kanban/ \
  .hermes/channel_directory.json \
  .hermes/.env \
  2>/dev/null || true

# Remove old backups (keep only last 7)
ls -t hermes_backup_*.tar.gz 2>/dev/null | tail -n +8 | xargs -r rm -f

# Update manifest
cat > MANIFEST.md << EOF
# Hermes Backup Manifest

- **Last Backup:** $(date '+%Y-%m-%d %H:%M:%S %Z')
- **Hostname:** $(hostname)
- **Backup File:** ${BACKUP_NAME}

## Contents
- memories/ (USER.md, memory files)
- SOUL.md (personality config)
- config.yaml (configuration)
- auth.json (authentication)
- state.db (state database)
- kanban.db (kanban database)
- sessions/ (conversation sessions)
- cron/ (cron jobs)
- skills/ (installed skills)
- platforms/ (platform configs)
- kanban/ (kanban data)
- channel_directory.json
- .env (environment variables)
EOF

# Git commit and push
git add -A
git diff --cached --quiet && echo "No changes to backup" && exit 0
git commit -m "Backup: ${TIMESTAMP}" --quiet
git push origin main --quiet 2>&1

echo "Backup completed: ${BACKUP_NAME}"
