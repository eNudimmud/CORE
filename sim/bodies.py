def body(body_class):
    return {"version":"1.0.0","body_id":"sim-"+body_class,"body_class":body_class,
            "dof":[],"sensors":[],"compute":{"architecture":"sim"},
            "battery":{"present":False},"capabilities":[]}
BODIES = [body(c) for c in ("keychain","intermediate","humanoid")]
