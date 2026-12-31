#!/bin/sh
#
# Güç kaynağına göre uyku düzeni (launchd her 30 saniyede bir, kök yetkisiyle çalıştırır):
#   Prizde : bilgisayar hiç uyumaz, kapak kapalıyken de. (Ekranın kararması ayrı bir ayardır; ona dokunulmaz.)
#   Pilde  : prizden çekildikten sonra 20 dakika uyanık kalır; süre dolunca
#            kapak kapalıysa ya da bilgisayar kullanılmıyorsa uyutulur. Kullanılıyorsa uyutulmaz.
#
# DENEME=1 ile çalıştırılırsa hiçbir ayarı değiştirmez, yalnız ne yapacağını yazar.
# Sınama için girdiler ortam değişkenleriyle verilebilir: NESTER_KAYNAK (AC|Pil), NESTER_KAPAK (Yes|No),
# NESTER_BOSTA (saniye), NESTER_UYKU_KAPALI (0|1), NESTER_BEKLE (saniye), NESTER_SIMDI (saniye).

LIMIT=${NESTER_PIL_SN:-1200}
STATE=${NESTER_DURUM:-/var/run/nester_guc_pil_baslangic}

say() { if [ -n "$DENEME" ]; then echo "$*"; fi; }
run() { if [ -n "$DENEME" ]; then echo "  yapılacak: $*"; else "$@"; fi; }

disabled=${NESTER_UYKU_KAPALI:-$(pmset -g | awk '/SleepDisabled/ {print $2}')}
if [ -n "$NESTER_KAYNAK" ]; then source=$NESTER_KAYNAK; elif pmset -g ps | head -1 | grep -q "AC Power"; then source=AC; else source=Pil; fi

if [ "$source" = "AC" ]; then
    rm -f "$STATE"
    [ "$disabled" = "1" ] || run pmset -a disablesleep 1
    say "priz: uyku kapalı (kapak kapalıyken de çalışır)"
    exit 0
fi

now=${NESTER_SIMDI:-$(date +%s)}
[ -f "$STATE" ] || echo "$now" > "$STATE"
start=$(cat "$STATE" 2>/dev/null || echo "$now")
elapsed=$((now - start))

if [ "$elapsed" -lt "$LIMIT" ]; then
    [ "$disabled" = "1" ] || run pmset -a disablesleep 1
    say "pil: $elapsed sn oldu; $LIMIT sn dolana kadar uyanık kalır"
    exit 0
fi

[ "$disabled" = "0" ] || run pmset -a disablesleep 0
lid=${NESTER_KAPAK:-$(ioreg -r -k AppleClamshellState -d 1 | awk -F'= ' '/"AppleClamshellState"/ {print $2; exit}')}
idle=${NESTER_BOSTA:-$(ioreg -c IOHIDSystem | awk '/HIDIdleTime/ {print int($NF/1000000000); exit}')}
# "Kullanılmıyor" eşiği: pildeki kendi uyku süren (Sistem Ayarları); "hiç" ise 20 dakika.
wait=${NESTER_BEKLE:-$(pmset -g custom | awk '/^Battery Power:/{b=1; next} /^AC Power:/{b=0} b && $1 == "sleep" {print $2 * 60; exit}')}
if [ -z "$wait" ] || [ "$wait" -le 0 ]; then wait=1200; fi

if [ "$lid" = "Yes" ] || [ "${idle:-0}" -ge "$wait" ]; then
    say "pil: süre doldu; uyutuluyor (kapak kapalı: $lid, boşta: ${idle:-0} sn)"
    run pmset sleepnow
else
    say "pil: süre doldu ama kullanılıyor (boşta: ${idle:-0} sn); uyutulmadı"
fi
