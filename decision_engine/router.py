PLAYBOOK_MAPPING = {
    "route_flap": {"job_id": 11, "playbook": "route_flap_fix.yml"},
    "mtu_mismatch": {"job_id": 12, "playbook": "mtu_fix.yml"},
    "interface_reset": {"job_id": 13, "playbook": "interface_reset.yml"},
    "bgp_reconvergence": {"job_id": 14, "playbook": "bgp_recovery.yml"}
}

def decide(alert):
    return PLAYBOOK_MAPPING.get(alert["type"])