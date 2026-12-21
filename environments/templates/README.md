# Environment templates

Copy this directory for one environment. Replace each `FILL` from that environment. A `FILL` slot means the record is not ready.

Secret values are `secret://` handles. Do not paste a raw password, key, or token.

The checker for a blank directory is `python3 environments/templates/check_templates.py --dir environments/templates`. Exit 2 and a `FILL` count is the expected result here.

The binding rules and the failure cases live in [the binding prototype](../../environment-binding/binding_prototype.py). A passing example is not this environment's configuration.
