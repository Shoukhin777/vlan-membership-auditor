# vlan-membership-auditor

Created and owned by Shoukhin.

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
