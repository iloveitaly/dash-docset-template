DOCSET_NAME := `jq -r .name metadata.json`
UPSTREAM_REPO := `jq -r .upstream_repo metadata.json`

default: build

# Install dependencies
setup:
    mise install

# Build the docset bundle
build:
    uv run scripts/generate_docset.py

# Get the latest version tag from the upstream repository
upstream_version:
    @gh release view --repo {{ UPSTREAM_REPO }} --json tagName -q .tagName

# Open the docset in Dash for local testing (macOS only)
preview: build
    open "{{ DOCSET_NAME }}.docset"

# Package the docset for distribution
dist: build
    @VERSION=$([ "{{ UPSTREAM_REPO }}" != "owner/repo" ] && just upstream_version || echo "latest"); \
    TARBALL="{{ DOCSET_NAME }}-${VERSION}.tgz"; \
    tar --exclude='.DS_Store' -cvzf "${TARBALL}" "{{ DOCSET_NAME }}.docset"; \
    echo "Created ${TARBALL}"

# Remove generated files
clean:
    rm -rf *.docset *.tgz


# GitHub Repository Setup
github_setup: github_repo_permissions_create github_repo_set_metadata github_ruleset_protect_master_create

GITHUB_PROTECT_MASTER_RULESET := """
{
  "name": "Protect master from force pushes",
  "target": "branch",
  "enforcement": "active",
  "conditions": {
    "ref_name": {
      "include": ["refs/heads/master"],
      "exclude": []
    }
  },
  "rules": [
    {
      "type": "non_fast_forward"
    }
  ]
}
"""

_github_repo:
  gh repo view --json nameWithOwner -q .nameWithOwner

github_ruleset_protect_master_delete:
  repo=$(just _github_repo) && \
    ruleset_name=$(echo '{{GITHUB_PROTECT_MASTER_RULESET}}' | jq -r .name) && \
    ruleset_id=$(gh api repos/$repo/rulesets --jq ".[] | select(.name == \"$ruleset_name\") | .id") && \
    (([ -n "${ruleset_id}" ] || (echo "No ruleset found" && exit 0)) || gh api --method DELETE repos/$repo/rulesets/$ruleset_id)

github_ruleset_protect_master_create: github_ruleset_protect_master_delete
  gh api --method POST repos/$(just _github_repo)/rulesets --input - <<< '{{GITHUB_PROTECT_MASTER_RULESET}}'

github_repo_permissions_create:
  repo_path=$(just _github_repo) && \
    gh api --method PUT "/repos/${repo_path}/actions/permissions/workflow" \
      -f default_workflow_permissions=write \
      -F can_approve_pull_request_reviews=true

github_repo_set_metadata:
  gh repo edit \
    --description "$(jq -r '.description' metadata.json)" \
    --homepage "$(jq -r '.homepage' metadata.json)" \
    --add-topic "$(jq -r '.keywords | join(",")' metadata.json)"

