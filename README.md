# Package catalogs and GitHub connection

Meadow package repositories use `package-catalog.json` at the root of their default branch. This is separate from the application's existing `catalog.json` files. Catalogs describe packages; archives are GitHub Release assets in the same repository. No GitHub Actions are needed.

Start with [package-catalog.example.json](package-catalog.example.json). An empty packages array is valid. Add entries after uploading archives to a release:

```json
{
  "packageId": "com.example.my-world",
  "title": "My world",
  "description": "A portable Meadow package",
  "version": 1,
  "minimumAppSchemaVersion": 34,
  "releaseAssetId": 123456,
  "sha256": "REPLACE_WITH_THE_ARCHIVE_SHA256"
}
```

Find the numeric asset ID using `gh api repos/OWNER/REPO/releases`. Calculate the checksum using PowerShell `Get-FileHash .\my-package.zip -Algorithm SHA256`. Validate before committing:

```powershell
python .\validate_catalog.py .\package-catalog.json
```

Public catalogs need no GitHub login. Private catalogs require the signed-in user's permission to the repository; their URLs are added manually. A source disconnect affects only that source. Account disconnect removes the local credential and private discovery cache, but leaves installed records and edits intact. Disconnect does not revoke authorization on GitHub; users can revoke it in GitHub Settings → Applications.

Only the built-in `breyhanaariel/Meadow-Packages` catalog can supply the `officialRepositories` list. Public and private catalogs cannot declare themselves official. Refresh is manual. Removing an official source persists until the user explicitly restores official sources.

## Register Meadow's GitHub App

The repository and the app's OAuth client registration are separate. Creating a repository does not create a Client ID.

1. Open GitHub Settings → Developer settings → GitHub Apps → New GitHub App.
2. Choose a unique Meadow app name and the Meadow repository as its homepage.
3. Enable Device Flow. Disable webhooks if unused. The native flow does not need a callback server or a client secret in the Android app.
4. Request repository **Contents: Read-only**. Metadata read access is implicit. Do not request write permissions.
5. Allow installation on any account so other Meadow users can connect their own selected repositories. Install it on your account and select `Meadow-Private-Packages`.
6. Copy the **Client ID**, not the App ID or a client secret, into local.properties:

```properties
GITHUB_CLIENT_ID=YOUR_PUBLIC_CLIENT_ID
```

Keep client secrets, private keys, and access tokens out of Gradle properties and source control. The Client ID itself is public configuration. Without it, public catalogs and local packages remain usable; GitHub sign-in explains that configuration is required.

Private repository owners must install the GitHub App and grant it access to their chosen repositories before Meadow can read them. An inaccessible or revoked source must not erase installed content.

Reference: https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app


## Canonical demonstration package direction

The Tea Party is the intended complete creative workspace package, containing the Wonderland universe and its associated projects; it is not a separate package for every project or a duplicate LMS publication dataset. Meadow owns authoring and scripts; LMS owns the independently seeded Wonderland consumption dataset. Keep the existing public catalog entry and release metadata unchanged until a compatible current-schema archive is built, validated, rights-cleared and authorized for distribution. The existing Wonderland Demo Data release is a historical package, not proof of compatibility with the current Meadow seed. Preserve its package identity for continuity assessment rather than registering an unverified duplicate. Public catalog entries must describe the archive actually offered. Private authoring and large media belong in authorized private package/media storage; do not include them in the public catalog or schema repository. No new Catalog Items are part of this reconciliation; Catalog data follows accepted Meadow M05. Package installation is distinct from LMS publication. No new release or media upload is implied by this documentation.

## Flutter workspace package registration (DATA-05A)

The owner approved the official **The Tea Party** Flutter package (`com.meadow.demo.theteaparty`, version 1) separately from the existing legacy Android Wonderland package. Register only after the candidate passes its owner-run checks, upload, and verified re-download. The optional top-level `flutterPackages` array uses the same package ID, title, description, version, numeric releaseAssetId and SHA-256 fields, plus `target: "flutter"`, `packageFormat: "meadow-tea-party-workspace"` and `formatVersion: 1`. Do not use the legacy Android minimum schema version for a Flutter archive. Existing Android clients continue to read only `packages`; preserve existing entries and officialRepositories exactly. No placeholder entry, release ID, or checksum. Flutter v1 import is the exact-digest-compatible seed path under DATA-05A, not a general catalog discovery/import implementation.
