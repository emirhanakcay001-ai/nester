#!/bin/sh
# Kaldırma:  sudo sh tools/power/kaldir.sh     (betiği siler ve uykuyu olağan hâline döndürür)
[ "$(id -u)" = "0" ] || { echo "Yönetici yetkisi gerekir:  sudo sh tools/power/kaldir.sh"; exit 1; }
launchctl bootout system/com.nester.guc 2>/dev/null || true
rm -f /Library/LaunchDaemons/com.nester.guc.plist /usr/local/sbin/nester-guc.sh /var/run/nester_guc_pil_baslangic
pmset -a disablesleep 0
echo "Kaldırıldı. Uyku olağan hâlinde: SleepDisabled = $(pmset -g | awk '/SleepDisabled/ {print $2}')"
