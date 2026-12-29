#!/bin/sh
# Kurulum (bir kez):  sudo sh araclar/guc/kur.sh       Kaldırma:  sudo sh araclar/guc/kaldir.sh
# Ne kurar: /usr/local/sbin/nester-guc.sh (betik) ve /Library/LaunchDaemons/com.nester.guc.plist (30 saniyede bir çalıştırır).
set -e
[ "$(id -u)" = "0" ] || { echo "Yönetici yetkisi gerekir:  sudo sh araclar/guc/kur.sh"; exit 1; }
D=$(cd "$(dirname "$0")" && pwd)
mkdir -p /usr/local/sbin
install -o root -g wheel -m 755 "$D/nester_guc.sh" /usr/local/sbin/nester-guc.sh
install -o root -g wheel -m 644 "$D/com.nester.guc.plist" /Library/LaunchDaemons/com.nester.guc.plist
launchctl bootout system/com.nester.guc 2>/dev/null || true
launchctl bootstrap system /Library/LaunchDaemons/com.nester.guc.plist
sleep 2
echo "Kuruldu."
echo "Şu an: $(pmset -g ps | head -1); SleepDisabled = $(pmset -g | awk '/SleepDisabled/ {print $2}')"
echo "Prizde: uyumaz (kapak kapalıyken de). Pilde: 20 dakika sonra uyur."
