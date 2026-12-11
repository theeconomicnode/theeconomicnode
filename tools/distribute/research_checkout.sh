#!/usr/bin/env bash
# research_checkout.sh <dir> [folder...]: sparse checkout of follows/ (or the folders named) from the private research repository, using the deploy key in
# $RESEARCH_DEPLOY_KEY (distribution/SETUP.md section 16). Repairs the usual paste damage (Windows line ends, lost line
# breaks, missing final newline) before use. Prints only the key's fingerprint, never the key.
set -euo pipefail
dir="$1"
key="$RUNNER_TEMP/research_key"
python3 - "$key" <<'PY'
import os, re, sys
k = os.environ['RESEARCH_DEPLOY_KEY'].replace('\r', '').strip()
m = re.match(r'(-----BEGIN [A-Z ]+-----)\s*(.*?)\s*(-----END [A-Z ]+-----)$', k, re.S)
if not m and re.sub(r'\s+', '', k).startswith('b3BlbnNzaC1rZXktdjE'):
    # only the middle of the key was copied (it is base64 of "openssh-key-v1"): put the BEGIN and END lines back
    k = '-----BEGIN OPENSSH PRIVATE KEY-----\n' + k + '\n-----END OPENSSH PRIVATE KEY-----'
    m = re.match(r'(-----BEGIN [A-Z ]+-----)\s*(.*?)\s*(-----END [A-Z ]+-----)$', k, re.S)
if m:
    body = re.sub(r'\s+', '', m.group(2))
    k = m.group(1) + '\n' + '\n'.join(body[i:i + 70] for i in range(0, len(body), 70)) + '\n' + m.group(3)
fd = os.open(sys.argv[1], os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
os.write(fd, (k + '\n').encode())
os.close(fd)
PY
if ! ssh-keygen -y -f "$key" > "$key.pub" 2>/dev/null; then
  # Say what the secret looks like without revealing it: which kind of text it starts with, and its size.
  python3 - "$key" <<'PY'
import sys
t = open(sys.argv[1]).read()
first = t.splitlines()[0] if t.strip() else ''
kind = ('the PUBLIC key (it starts with ssh-ed25519); the secret needs the private key' if first.startswith('ssh-')
        else 'the middle of a private key, but it does not decode (part of it is missing)' if first.startswith('b3BlbnNzaC1rZXktdjE')
        else 'a private key header' if first.startswith('-----BEGIN') else 'neither key format')
print(f'The secret holds {kind}; {len(t.splitlines())} lines, {len(t)} characters'
      + ('' if '-----END' in t else '; the END line is missing, so it was cut short') + '.')
PY
  echo "::error::RESEARCH_DEPLOY_KEY is not a readable private key. Re-run the command in distribution/SETUP.md section 16."
  exit 1
fi
echo "Deploy key fingerprint: $(ssh-keygen -lf "$key.pub" | cut -d' ' -f2)"
export GIT_SSH_COMMAND="ssh -i $key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
git clone --quiet --depth 20 --filter=blob:none --sparse git@github.com:theeconomicnode/research.git "$dir"
folders=("${@:2}"); [ ${#folders[@]} -gt 0 ] || folders=(follows)
git -C "$dir" sparse-checkout set "${folders[@]}"
git -C "$dir" config core.sshCommand "$GIT_SSH_COMMAND"
for f in "${folders[@]}"; do mkdir -p "$dir/$f"; done
