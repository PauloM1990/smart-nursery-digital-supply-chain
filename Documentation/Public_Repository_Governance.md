# Public Repository Governance

**Repository:** smart-nursery-digital-supply-chain  
**Purpose:** control publication risk for the public technical case study.

## 1. Publication classification

| Classification | Examples | Public repository |
|---|---|---|
| Public technical | Architecture, sanitized documentation, generic DAX/M, synthetic examples | Allowed after review |
| Internal working material | Working notes, draft evidence, intermediate exports | Not by default; review first |
| Restricted operational | Master Excel files, operational datasets, PBIX with source data, inventory valuation, CPPM detail | Do not publish |
| Secrets and personal data | Passwords, API keys, tokens, private keys, personal or confidential third-party data | Never publish |

## 2. Mandatory pre-publication gate

For every pull request:

1. **Scope review:** verify the file list and ensure every changed file is intended for publication.
2. **Content review:** inspect the complete diff, not only filenames.
3. **Data review:** check for master workbooks, datasets, PBIX files, exports, logs, personal data, supplier/customer confidentiality, costs, CPPM details, and inventory valuation.
4. **Secret review:** scan for credentials, tokens, private keys, connection strings, and embedded authentication material.
5. **History review:** when a sensitive item was previously committed, inspect relevant reachable history and references; do not assume deleting the current file removes prior commits.
6. **Approval:** the repository maintainer explicitly approves publication.
7. **Evidence:** record the review date, reviewer, scope, findings, and remediation in the PR or project decision log.

## 3. Required reviewer checklist

- [ ] Changed files are limited to the approved publication scope.
- [ ] Full diff reviewed.
- [ ] No master Excel workbook or operational dataset included.
- [ ] No PBIX or data export containing operational or economic information.
- [ ] No inventory costs, CPPM details, or valuation figures included.
- [ ] No credentials, tokens, private keys, or connection strings.
- [ ] No personal data or confidential supplier/customer information.
- [ ] Synthetic examples are clearly identified as synthetic.
- [ ] Relevant history reviewed if a prior exposure was identified.
- [ ] Maintainer approval recorded.

## 4. Automated controls

Automated secret scanning and code scanning may be enabled where supported by the repository plan and configuration. Their availability and alert status must be verified in GitHub Settings / Security before claiming coverage.

A passing scan is supplementary: it does not replace human review of files, diffs, datasets, business context, or Git history.

## 5. Incident response

If restricted content or a secret is published:

1. Stop further publication and do not merge the affected PR.
2. If a credential is involved, revoke or rotate it immediately.
3. Remove the content from current files and rewrite affected branch references when appropriate.
4. Assess whether the content qualifies for GitHub's sensitive-data removal process. General historical content may not qualify.
5. Document what was verified, what remains uncertain, and any external copies that cannot be controlled.
6. Do not claim complete purge unless independently confirmed.

## 6. Current repository safeguards

The project uses synthetic case-study data. Master workbooks, operational datasets, PBIX source files, inventory valuation, and CPPM details are excluded from public publication unless a specific sanitized artifact is explicitly approved.

This policy governs future publication. It does not certify that all historical Git objects, caches, forks, clones, or third-party archives have been erased.

## 7. Verified branch protection baseline

At the time of the GITHUB-001 review, the active ruleset for the default branch `main` was verified with: pull requests required before merge, at least one approving review, required status checks with strict up-to-date-branch enforcement, and force-pushes blocked. The configured required check context is `Secret and publication checks`. Bypass is disabled for the current user. The execution status of that check must be verified on the current pull-request head before integration; branch protection does not replace content review or maintainer approval.

## Approved synthetic workbooks

The project owner authorized publication of the following demonstration workbooks on 2026-12-06, including their simulated valuation figures. The workflow verifies each exact path and SHA-256 digest. A replacement requires a new review.

- Excel/Modelo_de_Datos_Aprobado_v1.5.xlsx (9a33375e4ba87102805ca9987ae6e4279b85e881dec881270eb95f997f0ad19e)
- Excel/Supply_Chain_Control_Plus_INV-002_Reconstruccion_Inventario_v1.7.xlsx (193d75c764e7e6828c9b5606194b4e32d56c2c5170fa0796c5152b191d76d920)
- Excel/Supply_Chain_Control_Plus_INV-003_Saldo_de_Apertura_v2.2_ACTUALIZADO.xlsx (5fec491c9f645cc3a02448f105250b362d7dccb525d16ed00dad2858c8763281)

## Approved Power BI demonstration

The owner confirmed that the desktop Power BI project uses synthetic data and approved its publication on 2026-12-06. The downloadable project in Power_BI/Inventario_de_Apertura.zip contains the report, semantic model and its imported demonstration data. SHA-256: 1fe32dbdde8719982bd6d95c0c0421348d8892bc4b1bb20432a6833691fdcbdb.

The six-page November public demonstration is distributed at Power_BI/Control_Tower_Power_BI.zip. It uses embedded demonstration data. Its SHA-256 is 058d9c10cdebebd3042b80923c24a3590fd4ae187616d855913da04a0742aea9.
