#!/usr/bin/env bash
# 本地出包：aapt2 → javac → d8 → zipalign → apksigner，不经 gradle。
# 用法：在 dist/apk-<slug>/ 内执行  SDK_ROOT=/home/user/apkbuild/sdk ./build.sh
# 依赖：JDK 17（javac/d8 需要）、build-tools 35.0.0、platforms/android-35。
set -euo pipefail
cd "$(dirname "$0")"

SDK_ROOT=${SDK_ROOT:-/home/user/apkbuild/sdk}
JAR="$SDK_ROOT/platforms/android-35/android.jar"
BT="$SDK_ROOT/build-tools/35.0.0"

read -r CODE NAME PKG OUT < <(python3 - <<'PY'
import json
c = json.load(open('apk-config.json', encoding='utf-8'))
print(c['version_code'], c['version_name'], c['package'], c.get('out', 'apk'))
PY
)
OUTFILE="../../dist/${OUT}-v${NAME}.apk"

rm -rf build && mkdir -p build/res build/gen build/classes build/dex

# 源 Manifest 不带 package（供 gradle 的 namespace）；aapt2 手工链必须有
sed 's|<manifest xmlns:android="http://schemas.android.com/apk/res/android">|<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="'"$PKG"'">|' \
  app/src/main/AndroidManifest.xml > build/AndroidManifest.xml

"$BT/aapt2" compile --dir app/src/main/res -o build/res/resources.zip
"$BT/aapt2" link -o build/unsigned.apk \
  -I "$JAR" --manifest build/AndroidManifest.xml -A app/src/main/assets \
  --java build/gen --min-sdk-version 21 --target-sdk-version 35 \
  --version-code "$CODE" --version-name "$NAME" build/res/resources.zip

# 模板占位符必须洗净：__PACKAGE__ / __PAPER__ 由 apk-config.json 灌入（漏灌即启动闪退）
PAPER=$(python3 -c "import json;print(json.load(open('apk-config.json')).get('paper','#F7F4EE'))")
rm -rf build/src && mkdir -p build/src && cp -r app/src/main/java/. build/src/
grep -rl "__PAPER__\|__PACKAGE__" build/src --include='*.java' | while read -r f; do
  sed -i "s|__PAPER__|$PAPER|g; s|__PACKAGE__|$PKG|g" "$f"
done
if grep -rq "__PAPER__\|__PACKAGE__" build/src --include='*.java'; then
  echo "占位符未洗净，停止出包"; exit 1
fi

# 注意：JDK 17 的 javac 不接受 -bootclasspath 与 -target 11 并用，只用 -classpath
javac -source 11 -target 11 -encoding UTF-8 -classpath "$JAR" \
  -d build/classes $(find build/src -name '*.java')

"$BT/d8" --lib "$JAR" --min-api 21 --release --output build/dex $(find build/classes -name '*.class')

python3 - <<'PY'
import os, sys, zipfile
src = 'build/dex/classes.dex'
d = open(src, 'rb').read()
if b'__PAPER__' in d or b'__PACKAGE__' in d:
    sys.exit('classes.dex 仍含占位符，拒绝签名')
with zipfile.ZipFile('build/unsigned.apk', 'a', zipfile.ZIP_DEFLATED) as z:
    z.write(src, 'classes.dex')
PY

"$BT/zipalign" -p -f 4 build/unsigned.apk build/aligned.apk

KS=/home/user/keys/runze-release.keystore
KP=/home/user/keys/runze-release.pass
APK_PASS=$(cat "$KP")

"$BT/apksigner" sign --ks "$KS" --ks-pass "pass:$APK_PASS" --key-pass "pass:$APK_PASS" --min-sdk-version 21 \
  --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true \
  --out "$OUTFILE" build/aligned.apk

"$BT/apksigner" verify --print-certs "$OUTFILE" | head -4
ls -l "$OUTFILE"
sha256sum "$OUTFILE"
