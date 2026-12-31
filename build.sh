#!/bin/bash
set -eu
: "${BT:?Set BT to Android Build Tools 35.0.0 directory}" "${JAR:?Set JAR to platform 35 android.jar}" "${KS:?Set KS to signing keystore path}" "${KSPASS:?Set KSPASS}"
mkdir -p out/classes
"$BT/aapt2" compile --dir res -o out/res.zip
"$BT/aapt2" link -I "$JAR" --manifest AndroidManifest.xml -A docs -0 mp4 -o out/app.apk out/res.zip
if [ -n "${ECJ:-}" ]; then
 java -jar "$ECJ" -1.8 -proc:none -bootclasspath "$JAR:$BT/core-lambda-stubs.jar" -d out/classes src/Main.java
else
 javac -source 8 -target 8 -bootclasspath "$JAR:$BT/core-lambda-stubs.jar" -d out/classes src/Main.java
fi
"$BT/d8" --min-api 26 --lib "$JAR" --output out out/classes/studio/afternine/player/*.class
(cd out; zip -q app.apk classes.dex)
"$BT/zipalign" -f 4 out/app.apk out/aligned.apk
"$BT/apksigner" sign --ks "$KS" --ks-pass env:KSPASS --out out/release.apk out/aligned.apk
"$BT/apksigner" verify --verbose out/release.apk
