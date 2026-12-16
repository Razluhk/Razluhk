#!/usr/bin/env bash
# Read the public numbers of a GitHub account into a JSON file.
#
# Usage: bash tools/numbers.sh <login> <output.json>
# Needs the GitHub CLI, signed in or with GH_TOKEN set.
set -euo pipefail

login="$1"
out="$2"

gh api graphql \
  -f login="$login" \
  -f up="is:pr is:public author:$login -user:$login" \
  -f merged="is:pr is:public is:merged author:$login -user:$login" \
  -f query='
    query($login: String!, $up: String!, $merged: String!) {
      user(login: $login) {
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
          nodes {
            name
            languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
              edges { size node { name } }
            }
          }
        }
      }
      upstream: search(query: $up, type: ISSUE) { issueCount }
      merged: search(query: $merged, type: ISSUE) { issueCount }
    }' > "$out"
