"""Deterministic 16-character Foundry document ids (stable across rebuilds)."""
import hashlib
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
def fid(*parts):
    h = int(hashlib.sha1("|".join(map(str, parts)).encode()).hexdigest(), 16)
    out = []
    for _ in range(16):
        h, r = divmod(h, 62); out.append(ALPHA[r])
    return "".join(out)
