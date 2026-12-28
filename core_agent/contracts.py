from enum import Enum
class State(str, Enum):
    SEALED = "sealed"
    DEGRADED = "degraded"
    NOMINATIVE = "nominative"

def latency_ok(band, ms):
    return ms >= 0 and {"reflex": ms < 20, "behavior": ms < 100, "agentic": ms > 500}.get(band, False)

def routine_compatible(routine, manifest):
    return (manifest["body_class"] in routine["valid_body_classes"]
            and set(routine["required_capabilities"]) <= set(manifest["capabilities"]))

def authorize(*args, **kwargs):
    # TODO: verified proof, lease, attestation and policy.
    return False
