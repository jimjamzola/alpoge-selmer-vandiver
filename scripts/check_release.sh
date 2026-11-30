#!/usr/bin/env bash
# Reproduce the text search of Section 7.2 of the paper.
#
# The script fetches the original release of the Lean proof at the pinned
# revision and searches every Lean file for the ways a Lean development can
# accept a statement without a proof that the kernel checks. It also lists the
# files that mention the directory SmallClassNumbers and checks how Main.lean
# reaches the declaration `bound`.
#
# Usage:
#   scripts/check_release.sh              fetch the release into ./release
#   scripts/check_release.sh DIR          use an existing clone in DIR
#
# The fetch downloads about 300 MB. The script does not build the release.
# The direct check is `#print axioms bound` in a build at this revision.

set -euo pipefail

REV=40e56bab026552e089d7afcfeff08d2defb9c005
URL=https://github.com/leanprover-community/riemann-hypothesis.git
DIR=${1:-release}

if [ ! -d "$DIR/.git" ]; then
  mkdir -p "$DIR"
  git -C "$DIR" init -q
  git -C "$DIR" remote add origin "$URL"
fi
if ! git -C "$DIR" cat-file -e "$REV^{commit}" 2>/dev/null; then
  echo "Fetching revision $REV (about 300 MB)..."
  git -C "$DIR" fetch -q --depth 1 origin "$REV"
fi

g() { git -C "$DIR" grep "$@" "$REV" -- '*.lean' || true; }

echo "Revision: $(git -C "$DIR" log -1 --format='%H %ad' "$REV")"
echo "Lean files: $(git -C "$DIR" -c core.quotepath=off ls-tree -r --name-only "$REV" | grep -c '\.lean$')"
echo

echo "Searches that should return nothing:"
printf '  %-30s %s\n' "axiom declarations" "$(g -l -E '^[[:space:]]*(private |protected )?axiom\b' | wc -l) files"
for w in sorry admit native_decide sorryAx ofReduceBool implemented_by; do
  printf '  %-30s %s\n' "$w" "$(g -l -w -F "$w" | wc -l) files"
done
echo

echo "Files that mention SmallClassNumbers:"
g -l -F SmallClassNumbers | sed "s|^$REV:|  |"
echo

echo "How Main.lean reaches bound:"
git -C "$DIR" show "$REV:src/Main.lean" | grep -n -E 'import|riemannHypothesis' | sed 's/^/  Main.lean:/'
git -C "$DIR" show "$REV:src/Supplements/Kernels/MainTheoremsAll.lean" | sed 's/^/  MainTheoremsAll.lean: /'
echo

echo "The declaration itself:"
git -C "$DIR" show "$REV:src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/CorGKOf.lean" \
  | grep -n -E '^theorem bound\b' | sed 's/^/  CorGKOf.lean:/'
