# Contributing to The Craft

The Craft uses one main contribution type: **knowledge**.

| | Knowledge |
| --- | --- |
| Purpose | Understanding — permanent, reusable documentation |
| Location | `content/docs/` |
| Branch | `knowledge/<subject>` |
| PR title | `Knowledge: <Subject>` |
| Commits | `docs(<scope>): <description>` |
| PR template | `knowledge.md` |

**Knowledge is about maintaining reusable understanding.**

Knowledge contributions are independent documentation changes. They happen whenever there is a real reason to create, expand, correct, or reorganize technical documentation.

## Knowledge workflow

Examples: document Java HashMap internals, explain Docker networking, expand notes on database indexing, correct an existing explanation, add tested code examples to a technical page.

### Branch

```text
knowledge/<subject>
```

Examples: `knowledge/java-hashmap`, `knowledge/docker-networking`, `knowledge/database-indexes`.

### PR title

```text
Knowledge: <Subject>
```

Examples:

- `Knowledge: Java HashMap internals`
- `Knowledge: Docker networking fundamentals`

### Commits

```text
docs(java): document hashmap internals
docs(docker): explain container networking
```

### What goes in the PR

- Changes to pages under `content/docs/`, with frontmatter and `meta.json` following the existing Fumadocs conventions.

## Local verification

Before opening a PR that touches the documentation or the application:

```bash
pnpm lint
pnpm types:check
pnpm build
```

## Notes

- Old session notes are archived under `archive/sessions/` for reference and are not part of the website.
- Do not add archived session material back into the site navigation, search, or README.
