#!/bin/bash
# ChatGPT, 2026-12-21.
set -eu
tool="$(dirname "$0")/md-section"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cat > "$d/in" <<'MD'
<!--
## ignored THIS
-->
# API

## current THIS

### ME

~~~text
## fake THIS
### You
~~~

### You

## older

### You

old reply
MD
cat > "$d/extract" <<'MD'
## current THIS

### ME

~~~text
## fake THIS
### You
~~~

### You

MD
perl "$tool" extract "$d/in" > "$d/actual"
cmp "$d/extract" "$d/actual"
printf 'new reply\n' | perl "$tool" reply "$d/in" > "$d/updated"
sed '/^## older/i new reply\n' "$d/in" > "$d/expected"
cmp "$d/expected" "$d/updated"
if printf 'again\n' | perl "$tool" reply "$d/updated" > /dev/null 2>&1; then
    echo "accepted existing reply" >&2; exit 1
fi
printf '\n## duplicate THIS\n' >> "$d/in"
if perl "$tool" extract "$d/in" > /dev/null 2>&1; then
    echo "accepted duplicate marker" >&2; exit 1
fi
printf '# no marker\n' > "$d/in"
if perl "$tool" extract "$d/in" > /dev/null 2>&1; then
    echo "accepted missing marker" >&2; exit 1
fi
echo "md-section: all tests passed"
