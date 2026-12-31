#!/bin/bash
# Builds app/train.apk with the plain Android command line tools.
#   BT=<build-tools folder> JAR=<android.jar> KEY=<keystore> KEYPASS=<password> tools/build_apk.sh
# The signing key is never stored in this repository. Phones only accept a new APK signed with the same key.
set -e; cd "$(dirname "$0")/.."; T=$(mktemp -d); code=$(grep -oP 'SHELL = \K\d+' android/src/app/train/desert/Main.java)
mkdir -p $T/assets/www $T/cls; cp -r index.html version.json *.js tex phys $T/assets/www/
$BT/aapt2 compile --dir android/res -o $T/res.zip
$BT/aapt2 link -o $T/a.apk -I $JAR --manifest android/AndroidManifest.xml --min-sdk-version 24 --target-sdk-version 34 --version-code $code --version-name 1.$code -A $T/assets $T/res.zip
javac -nowarn -encoding UTF-8 -parameters -source 8 -target 8 -bootclasspath $JAR -d $T/cls android/src/app/train/desert/*.java 2>&1 | grep -v "warning\|Picked" || true
$BT/d8 --release --min-api 24 --lib $JAR --output $T $(find $T/cls -name '*.class')
(cd $T && zip -q a.apk classes.dex); $BT/zipalign -f 4 $T/a.apk $T/b.apk
$BT/apksigner sign --ks "$KEY" --ks-pass env:KEYPASS --out app/train.apk $T/b.apk; rm -f app/train.apk.idsig; $BT/apksigner verify --print-certs app/train.apk | head -2; ls -la app/train.apk; rm -rf $T
