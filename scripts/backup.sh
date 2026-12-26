#!/bin/sh
cd "$(dirname "$0")/.."
mkdir -p backups
if [ -f data/inventory.db ]; then
  cp data/inventory.db "backups/inventory-$(date +%Y%m%d-%H%M%S).db"
  echo "Backup created in backups/"
else
  echo "Database not found. Run the application first."
fi
