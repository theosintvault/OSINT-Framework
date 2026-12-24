# OSINT Framework

> Note: This fork tracks the upstream OSINT Framework resource catalog and its metadata. The live framework runs at https://osintframework.com and its frontend source is maintained by the upstream project.

This is a working fork of [lockfale/OSINT-Framework](https://github.com/lockfale/OSINT-Framework). It keeps a copy of the resource tree for local review and maintenance. The upstream project owns the original framework and its public site.

## Upstream

- Project: https://github.com/lockfale/OSINT-Framework
- Live site: https://osintframework.com

## Fork scope

This repository is a resource catalog, not a separate OSINT Vault web application. Review the upstream project before proposing changes that affect the shared resource tree.

## Resource markers

- `(T)`: install and run the tool locally.
- `(D)`: Google search operator query.
- `(R)`: account registration is required.
- `(M)`: edit the URL to add the search term.

## Resource metadata

Each tool entry in `arf.json` can include:

| Field | Meaning |
|---|---|
| `description` | What the resource does |
| `status` | `live`, `degraded`, `down`, or `deprecated` |
| `pricing` | `free`, `freemium`, or `paid` |
| `bestFor` | Main use case |
| `input` | Accepted input |
| `output` | Returned result |
| `opsec` | `passive` or `active` |
| `opsecNote` | Operational security note |
| `localInstall` | Whether local installation is required |
| `googleDork` | Whether the entry is a Google dork |
| `registration` | Whether registration is required |
| `editUrl` | Whether the URL needs manual editing |
| `api` | Whether an API is available |
| `invitationOnly` | Whether access requires an invitation |
| `deprecated` | Whether the resource is deprecated |

## Contributing

Check that a proposed resource is publicly accessible and belongs in the relevant category. Confirm the URL and describe access requirements. Submit changes through a pull request.

For upstream updates and ownership, use the upstream repository rather than this fork.
