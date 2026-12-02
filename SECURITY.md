# Security Policy

## Scope

This repository documents a simulated digital supply chain case study. Public content must remain limited to sanitized technical documentation, synthetic examples, and code explicitly approved for publication.

## Reporting a security issue

Do not publish credentials, access tokens, private keys, personal data, confidential supplier/customer information, or operational source files in issues or pull requests.

If you discover an exposed credential or other security-sensitive information:
1. Revoke or rotate the credential immediately, where applicable.
2. Avoid quoting or redistributing the exposed value.
3. Report the issue privately to the repository maintainer. GitHub's private vulnerability reporting feature may be used if it is enabled for this repository; its availability must be checked in repository security settings. If unavailable, use an appropriate private contact channel or GitHub Support.
4. Include the affected path, commit or reference, and the nature of the exposure without reproducing the secret.

## Publication safeguards

Before publishing, contributors must:
- Review changed files and the complete diff.
- Confirm that only approved, sanitized files are included.
- Exclude master Excel workbooks, operational datasets, PBIX files, exports, logs, credentials, tokens, personal data, and confidential business information.
- Exclude inventory costs, CPPM details, and monetary valuation figures unless explicitly approved for public release.
- Check current files and, when relevant, commit history for accidental disclosure.
- Never treat a clean automated scan as proof that a publication is safe.

## Scope limitations

This policy does not guarantee removal of content already copied to forks, clones, caches, archives, or third-party systems. Rewriting a branch changes reachable references; it does not by itself prove that all historical Git objects have been purged.
