# NovaKeyStore · Pre-stable contract

[Français](README.md) · Local contracts [FR](novaOS/docs/novakeystore/contrat.fr.md) · [EN](novaOS/docs/novakeystore/contrat.en.md)

**Lot 09A is a documentation release.** The 28 November 2026 decision requires a custody service before v0.30.0. This repository describes proposed operations. It delivers no service, selector, client, key or qualified custody guarantee.

NovaAuth authenticates the principal and session. The contract assigns NovaKeyStore the decision to permit a particular instance to perform an operation with a key version. Read, use and administration rights remain separate. Root gets no implicit rights. Auth possession and recovery mechanisms, P9 storage, network clients, SDK contracts, privileged kernel mechanisms and system policies retain their owners.

## Reading the contracts in context

The local language links work directly. The relative link to `../api-publiques/contrat.*.md` needs the complete tree. Follow it from the public versions below. The original text is unchanged.

| Document | Pinned public revision |
|---|---|
| NovaKeyStore | [FR](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/novakeystore/contrat.fr.md) · [EN](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/novakeystore/contrat.en.md) |
| Cross-component API contract | [FR](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/contrat.fr.md) · [EN](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/contrat.en.md) |
| NovaFS | [Recovery limits](https://github.com/NaviStorm/NovaOS/blob/5216a8008ffb96a18d2df03f228acb9d10bd2bce/novaFS/docs/novafs-recovery.md) |
| NovaOS | [Registry](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/registre.csv) · [Native history](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/catalogue/historique-natif.csv) · [Reproduction](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/novaOS/docs/api-publiques/catalogue/reproduction.md) |

The six Git references across the two contracts were checked at their revisions. Availability of the three shared external citations (TCG and Android) was not checked. Those materials remain subject to their publishers’ terms.

## Scope and provenance

Public NovaOS base `23a80e9e43ec57871b0205628e01f20d03eb3257`. Two contracts, 29,386 bytes. The [notice MIT](novaOS/LICENSE) adds 1,066 bytes to the distribution. Retain the copyright and permission notice. All three Git modes are `100644`. NovaSDK already supplies this notice in the system assembly. Identical copies under `components/LICENSE` and in the catalogue remain outside the projection.

The [mapping](migration/history.tsv) covers all 663 ancestors including the base. Each row gives the source SHA, original parents, applicable projected SHA and reason. The 32 `outside` states predate the selected paths and have an empty target. The 628 `unchanged` states inherit the projection. Three `projected` states preserve raw authors, committers, dates, offsets and messages. Only trees and parents are rebuilt. No NovaOS parent enters the delivered graph.

| NovaOS | Projection | Change |
|---|---|---|
| `3294ebf48849de02b97e57b6990205ed66b891dd` | `1d0debfd29da165911ad27976148364e157afef7` | Notice at its current path, identical to the [earlier root notice](https://github.com/NaviStorm/NovaOS/blob/ded57a4734ba3d008b819e57821ed87afd6c9807/LICENSE) |
| `995aad4dbec8d722f276ac0f9134917738189e86` | `b6b0bc3e6d2a58b38cfae2a060a7cb7d1efd4ce7` | Bilingual contracts enter the selected lineage |
| `ba398f73d57c37738fabfc0e0f1fae6bbee55532` | `8262966181de767859a74d637e6228d1f2bed515` | Only the two NovaFS recovery links change |

Both initial integrated texts match the objects in the [side revision](https://github.com/NaviStorm/NovaOS/blob/797c132921feaceb7b5c10dbf0b5c0b65bac5e02/novaOS/docs/novakeystore/contrat.en.md) `797c132921feaceb7b5c10dbf0b5c0b65bac5e02` and the [catalogue reference](https://github.com/NaviStorm/NovaOS/blob/cc4f80099881c580d7c8d3632b55a0ee641fa7be/novaOS/docs/api-publiques/registre.csv) `cc4f80099881c580d7c8d3632b55a0ee641fa7be`. These lineages are cited without import. NovaOS retains the catalogue and its historical objects.

## Verification and limits

The [inventory](migration/inventory.json) maps each operation to its position in each language, identifier and authority. All fifteen proposals match the registry and catalogue. `keystore.audit` identifies operation `keystore.watch`. The additional `identity.crypto` reference belongs to the identity domain. Status remains `proposed`, `IPC-proposed`, `design`, `pre-v0.30.0`, `not-run`, with no selector. Name agreement alone establishes neither full semantic equivalence nor operation.

New checks in this lot cover bytes, modes, redistribution terms, Git links, history, parentage and mappings. The [08C record](https://github.com/NaviStorm/NovaOS/blob/23a80e9e43ec57871b0205628e01f20d03eb3257/components/raccordement/novaauth/retrait/evidence/abi.txt) is reused after checking all twenty hashes. Its nine ABI checks, 48 existing selectors and five registry checks remain historical evidence. No build, functional suite, guest or hardware run was needed for documentation.

From this release, use Python 3.9 or later and Git with a complete NovaOS object store including both side revisions above. The [verifier](migration/verify.py) reads Git objects offline. The first command also checks the working files.

```sh
shasum -a 256 -c migration/SHA256SUMS
python3 -IB migration/verify.py "$NOVAOS"
```

Set `NOVAOS` to the historical repository path. The [manifest](migration/SHA256SUMS) covers every file except itself. The two inventory list digests use sorted paths, one UTF-8 line per file, lowercase SHA-256 hex, two spaces, relative path and LF. The second list includes the notice. Local checksums provide no signature.

The private backup chain restored the required objects and index independently. Unchanged local states rely on earlier restoration evidence within its original scope. Recovery of non-exportable secrets is outside that evidence. To return to the full context, read the contracts at the public base above. This lot adds no NovaOS lock, removal or registry change. Any future documentation integration needs review and must preserve registry paths and SDK ownership of the notice.
