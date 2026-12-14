# Gesellschaft Starter

A small Obsidian vault for keeping engineering decisions, sources, and verification notes useful to humans and AI assistants. This standalone example is inspired by a private knowledge base. All included examples are fictional; no private vault content or integrations are included.

## Quick start

Open `vault/` as a vault in Obsidian, then open `Home`. Follow the example project from its decision to its verification record. Duplicate the templates when adding your own projects.

Optional: from the repository root, run `python tools/check_links.py vault` (Python 3.10+, no dependencies). Run the tests with `python -m unittest discover -s tests -v`. The checker validates simple vault-local Markdown links with explicit relative paths; it is not a complete Obsidian parser.

## Retrieval conventions

Start from the project index. Cite the source note and check its date and status. A proposal is not a confirmed decision, and a documented check is not a fresh test run. If a source is missing, say so. Do not copy secrets or private chat transcripts into a shared vault.

## Scope

This is a starter template, not a production retrieval service or an MCP server. No adoption figures or deployed integrations are claimed.
