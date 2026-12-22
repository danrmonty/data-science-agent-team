# Environment templates

Copy this directory for one environment. Replace each `FILL` from that environment. A `FILL` slot means the record is not ready.

Secret values are `secret://` handles. Do not paste a raw password, key, or token. `platform_supplier` is a name. Use `none` when the chain has no shared platform, and set `scoring_path` to `none` as well. A name is not evidence.

The control record also names the approved instruction digest, the tool-policy handle, an independent approval channel, an audit-log handle, and the egress allowlist. An empty allowlist denies all network access. `FILL` means no live tools yet; do not turn `FILL` into allow-all. These values are deployment inputs, not a claim that a runtime is installed. See [secure deployment](../../rollout/security.md).

The checker for a blank directory is `python3 environments/templates/check_templates.py --dir environments/templates`. Exit 2 and a `FILL` count is the expected result here.

The binding rules and the failure cases live in [the binding prototype](../../environment-binding/binding_prototype.py). A passing example is not this environment's configuration.
