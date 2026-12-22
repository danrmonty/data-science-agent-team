# Environment binding

Agents read filled environment records. They do not read this note as configuration. When the chain includes shared-platform, the record names one platform supplier. Every seat on that chain reads the same name and the handle for the record it already writes.

Copy [environments/templates](../environments/templates/README.md) for one environment. Replace each `FILL`. Use `secret://` handles. Production and non-production artifact stores are different handles. Only the Release worker holds the promotion tool. Online learning stays `off` unless a promise id is recorded. The prediction plane is read-only.

`python3 environment-binding/binding_prototype.py` checks one example and five mutants: an inlined secret, a shared store, the promotion tool on the evaluation steward, online learning with no promise, and a prediction plane that can write. A passing example is not a production environment.

Blank templates are supposed to fail. `python3 environments/templates/check_templates.py --dir environments/templates` exits 2 and reports the `FILL` count.
