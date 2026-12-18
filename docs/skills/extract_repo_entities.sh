#!/usr/bin/env bash
# Generate a compact (~1-3k token) workspace entity reference for voice dictation
{
  echo "# Workspace Entity Reference"
  echo "## Repository Files"
  git ls-files | head -n 250
  if [ -f .env.example ]; then
    echo -e "\n## Environment Variables"
    grep -E "^[A-Z0-9_]+=" .env.example | cut -d= -f1
  fi
  if [ -f package.json ]; then
    echo -e "\n## Package Scripts"
    node -e "const p=require('./package.json'); console.log(Object.keys(p.scripts||{}).join('\n'))"
  fi
  echo -e "\n## Branches & Tags"
  git for-each-ref --count=20 --sort=-committerdate --format='%(refname:short)' refs/heads refs/tags
} > repo_entities.md
