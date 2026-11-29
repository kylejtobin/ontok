# The w3id.org registration

Every Ontok name is a permanent address under `https://w3id.org/ontok`. This directory holds the registration that makes those addresses resolve.

## What w3id.org is

[w3id.org](https://w3id.org/) is a permanent redirection service run by the W3C Permanent Identifier Community Group. It hosts no files. Each project has one directory of redirect rules in a public repository, [perma-id/w3id.org](https://github.com/perma-id/w3id.org). Ontok's names point at w3id.org so that they keep working if the project's hosting ever moves: the names stay the same and only the redirect changes.

## What is here

`ids/ontok/` is the directory exactly as it is submitted to the registry.

| File | What it is |
| --- | --- |
| `ids/ontok/.htaccess` | The redirect rules and the maintainer's contact details |
| `ids/ontok/README.md` | The identifier and maintainer information shown in the registry |

Once the registration is accepted, the registry's copy controls the redirects. A change is made here first and then sent to the registry.

## How the names resolve

| Address | A request for Turtle gets | Any other request gets |
| --- | --- | --- |
| `https://w3id.org/ontok` | The current ontology | The project page |
| `https://w3id.org/ontok/shapes` | The current shapes | The project page |
| `https://w3id.org/ontok/X.Y.Z` | The ontology of that release | That release's source |
| `https://w3id.org/ontok/X.Y.Z/shapes` | The shapes of that release | That release's source |
| `https://w3id.org/ontok/ontok.ttl` | The current ontology, always | The current ontology, always |
| `https://w3id.org/ontok/shapes.ttl` | The current shapes, always | The current shapes, always |

A term such as `https://w3id.org/ontok#Outcome` resolves through the first row. The part after `#` is not sent to the server, so every term leads to the ontology that defines it.

The current files are served from GitHub Pages, which sends Turtle with the correct content type. A release is served from a snapshot under `ontology/releases/X.Y.Z/` that is never changed after it is published.

## Before the request is sent

The registry requires every redirect target to be live before a request is opened.

- [ ] The ontology and shapes are on `main`.
- [ ] GitHub Pages is enabled for the repository.
- [ ] Release 0.1.0 exists: a snapshot under `ontology/releases/0.1.0/` and a `v0.1.0` tag.
- [ ] Each target returns the expected content type:

  ```sh
  curl -sIL https://kylejtobin.github.io/ontok/ontology/ontok.ttl | grep -iE '^(HTTP|content-type)'
  curl -sIL https://kylejtobin.github.io/ontok/ontology/ontok.shapes.ttl | grep -iE '^(HTTP|content-type)'
  curl -sIL https://kylejtobin.github.io/ontok/ontology/releases/0.1.0/ontok.ttl | grep -iE '^(HTTP|content-type)'
  curl -sIL https://kylejtobin.github.io/ontok/ | grep -iE '^(HTTP|content-type)'
  ```

- [ ] The registry's own checker passes on the directory, run from a fork of the registry:

  ```sh
  (cd tools/check && npm ci)
  node tools/check/bin/w3id-check.js ids/ontok
  ```

## The request

The request is one commit in a fork of the registry that adds `ids/ontok/`, opened as a pull request.

**Commit message and pull request title**

```
ontok: add redirects for the Ontok ontology namespace
```

**Pull request description**

```markdown
## Brief description

Adds the identifier `/ontok/` for Ontok, an open core ontology for an
organization's work: https://github.com/kylejtobin/ontok

- `https://w3id.org/ontok` redirects to the ontology (Turtle) or the project page.
- `https://w3id.org/ontok/shapes` redirects to its SHACL shapes.
- `https://w3id.org/ontok/X.Y.Z` redirects to one release.

All targets are live. The ontology is a draft at version 0.1.0.

I am the maintainer listed in the directory.
```

## After it is accepted

- [ ] Each address in the table above returns what the table says:

  ```sh
  curl -sI -H 'Accept: text/turtle' https://w3id.org/ontok
  curl -sI -H 'Accept: text/html'   https://w3id.org/ontok
  curl -sI                          https://w3id.org/ontok
  curl -sI -H 'Accept: text/turtle' https://w3id.org/ontok/shapes
  curl -sI -H 'Accept: text/turtle' https://w3id.org/ontok/0.1.0
  ```
