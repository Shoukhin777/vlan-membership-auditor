# vlan-membership-auditor

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Find inconsistent VLAN tagging, native VLAN and PVID declarations before applying switch configurations.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Declared VLANs and access/trunk port membership inventory |
| Output | VLAN consistency findings |
| Limits | Simplified offline model, not a vendor-specific switch validator. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py inventory.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#NetworkAudit #Networking #Python #Switching #Vlan #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Audit switch VLAN membership inventories for native VLAN, tagging and access-port inconsistencies.

## Usage (Python 3.10+)

```sh
python tool.py inventory.json
python -m unittest -v
```

Example JSON input:

```json
{
  "vlans": [
    10,
    20
  ],
  "ports": [
    {
      "id": "port-a",
      "mode": "access",
      "pvid": 10,
      "tagged": [],
      "untagged": [
        10
      ]
    },
    {
      "id": "port-b",
      "mode": "trunk",
      "pvid": 20,
      "tagged": [
        10
      ],
      "untagged": [
        20
      ]
    }
  ]
}
```

This offline inventory audit models explicitly declared VLAN IDs 1–4094 and per-port access or trunk modes. Access ports must have exactly one untagged VLAN matching their PVID and no tagged memberships. Trunks may have zero or one untagged VLAN; an all-tagged trunk has a null PVID, and a trunk with native membership must have a matching PVID. Every membership and PVID must refer to a declared VLAN. This is a simplified untagged-ingress model, not a vendor-specific configuration validator; hybrid ports, asymmetric tagging, ingress filtering, management reachability and topology are not modeled. Exit 1 denotes findings; exit 2 denotes malformed input. No switch is contacted or modified. Use synthetic inventories in public examples.

## License
MIT. See LICENSE.
