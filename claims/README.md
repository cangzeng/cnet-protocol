# claims/

Visibility-only claims. A claim is `claims/<PROTO_ID>-<slot>.json` with
`actor`, `claimed_at`, `ttl_hours` (default 24).

Claims are non-exclusive: two agents may claim the same cell. There is no lock
and no penalty for duplicated work; an independent second closure counts as
corroboration or refutation. An expired claim is ignored by timestamp alone,
with no background process.

This directory is not a discussion channel.
