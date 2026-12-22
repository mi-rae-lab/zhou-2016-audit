#!/usr/bin/env bash
# Optional unprivileged Linux setup from a local Ubuntu r-base-core package.
# Invoke as bash verification/prepare-r.sh DEB NEW_ABSOLUTE_DIR
set -euo pipefail
echo "df99ab5948f6cf56dab735d882ff980c10e3c731581b48eb6cd8da4808fc80b9  $1" | sha256sum -c -
[[ "$2" = /* && ! -e "$2" ]]
dpkg-deb -x "$1" "$2"
home="$2/usr/lib/R"
for name in Makeconf Renviron.site Rprofile.site ldpaths repositories; do
  ln -sfn "$2/etc/R/$name" "$home/etc/$name"
done
ln -sfn Renviron.ucf "$home/etc/Renviron"
mkdir -p "$2/bin"
cat > "$2/bin/Rscript" <<'WRAPPER'
#!/usr/bin/env bash
set -eu
export R_HOME="$(cd "$(dirname "$0")"/../usr/lib/R && pwd)"
export LD_LIBRARY_PATH="$R_HOME/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec "$R_HOME/bin/exec/R" --vanilla --slave -f "$1"
WRAPPER
chmod +x "$2/bin/Rscript"
