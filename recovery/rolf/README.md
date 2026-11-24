# Rolf: historical sanitized recovery capsule

**Source:** the existing file `ROLF_PORTABLE_SEED_20261122.json` on Greg, exported 22 November 2026. **Copied to a separate, reviewable branch in the user's private GTRCM repository on 24 November 2026.**

This is a backup of an intentionally **limited, privacy-filtered knowledge-navigation export**, not of all GTRCM research, original private conversations, child chats, authentication material, operational state, or a running ChatGPT model. The raw JSON is stored as a compressed, base64 ASCII text capsule to keep the transfer exact and independently checkable.

### Reconstruct without Greg or Mac

On any new machine with **authorized access to this private GitHub branch** and Python 3.12 or later:

```bash
python3 recovery/rolf/recover_seed.py verify
python3 recovery/rolf/recover_seed.py restore --output /tmp/rolf-historical-seed.json
python3 -m unittest discover -s recovery/rolf -p 'test_recover_seed.py' -v
```

The verifier checks **both** SHA-256 hashes (raw JSON and gzip), bounded decompression, strict wrapper and payload schemas, historical privacy/authority boundaries, the embedded canonical payload checksum, and the known 8 curated topics / 10 source cards. Restoring requires an explicit new path; it never overwrites an existing file, follows an output symlink, or sends a message. Local restored files are created with mode `0600`. Github Actions also runs the same tests on its own fresh virtual machine.

### Historical source identity

- Source raw SHA-256: `b3b11f5bc242ab167f71d8ae2c0aa01300241f35b68de9c126f20fea9445588d`
- Gzip SHA-256: `5a7c63be4a87732b1ea907d4f130b83c70eb633174fbff1bc8ef617e1ee8cfb4`
- Raw source size: **54 803 bytes**; compressed source: **14 718 bytes**
- The same raw-source SHA was verified on a distinct MacBook Air on 23 November, when it was reachable. On 24 November the Mac was reported offline by the device connector; that does not invalidate the existing copy but means the Mac cannot be relied upon as an *available live reserve* right now.

### Important limits

- The seed's original source-checks reflected **22 November only**. Later changes to original manual and routing files are known; the archived record is **not current authoritative source truth**. Do not silently update hashes or elevate the newer version based on the hash alone.
- SHA-256 protects integrity **relative to the pinned values**. It does not cryptographically authenticate a ChatGPT participant, guarantee scientific validity, or prove that the GitHub account or code will remain accessible indefinitely.
- GitHub Actions and the GitHub repository share a platform failure domain; they do **not** count as two independent backups.
- A true full-source recovery must additionally verify copies of the original research corpus and legitimate rights to retrieve them. Original conversation data, credentials and unreviewed personal data remain excluded.
- This package grants **no** sending permission, operator role, session activation, collective decision, or ChatGPT self-continuity. The historical `PAUSE_UI_WRITES` remains untouched on Greg.
- As a draft branch, the capsule can be lost if the branch is deleted. Preserve and verify it in other *authorized* independent storage before treating any single GitHub branch as permanent disaster recovery.

**Source/related issues:** [GTRCM #177](https://github.com/martintommerstigen/GTRCM/issues/177), [PR #179 (tested source handoff)](https://github.com/martintommerstigen/GTRCM/pull/179). This copy is a distinct recovery layer, not a replacement for PR #179.
