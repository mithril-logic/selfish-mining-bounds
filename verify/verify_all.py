#!/usr/bin/env python3
"""One-command verifier (Python 3 standard library only).

    python3 verify/verify_all.py

Checks, in order:
 1. sha256 of every certificate file listed in SHA256SUMS (repo files and the release assets in release-assets/);
 2. headline upper certificate (alpha 9/20, T 2000, rho 67005787/10^8): CERT_OK for the printed AND the corrected
    truncation compensation, exact max residual g < 0;
 3. supporting upper certificates T = 1000 (rho 0.67006) and T = 250 (rho 0.67078): CERT_OK, both variants;
 4. lower policy certificate (alpha 9/20, T 1500, rho 67005786/10^8, under-paying M = untruncated rewards for this
    policy): exact min residual g_lo > 0, i.e. REV(policy) > 0.67005786;
 5. negative controls are rejected (tampered certificate; rho = 0.66 at T = 95; positive-gain policy at the
    2026-11-26 point rho = 0.67045, T = 250, in the corrected N);
 6. exact identity behind erratum E2 (Fractions, d = 1..60, alpha = 9/20 and 19/40).
Last output line: PASS or FAIL (exit status 0 / 1)."""
import hashlib, os, subprocess, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import check_cert as cc
from verify_compensation import exact_identity

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def run(script, *args):
    r = subprocess.run([sys.executable, os.path.join(HERE, script)] + list(args), cwd=ROOT,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = r.stdout.decode().strip()
    print(out)
    return r.returncode, out

def main():
    ok = True
    def need(cond, msg):
        nonlocal ok
        print(("ok:   " if cond else "FAIL: ") + msg, flush=True)
        ok = ok and bool(cond)
    os.chdir(ROOT)
    print("== 1. file hashes (SHA256SUMS)")
    for line in open("SHA256SUMS"):
        if not line.strip():
            continue
        h, name = line.split(None, 1); name = name.strip()
        if not os.path.isfile(name):
            need(False, "%s missing%s" % (name, " (download it from release v1.0: sh verify/fetch_release_assets.sh)"
                                          if name.startswith("release-assets/") else ""))
            continue
        need(sha(name) == h, "sha256 %s" % name)
    if not ok:
        print("FAIL"); sys.exit(1)

    print("== 2. headline upper certificate")
    main_cert = "release-assets/upper_a45_T2000_rho67005787.txt.gz"
    rc, out = run("check_cert.py", main_cert, "both")
    need(rc == 0 and out.endswith("CERT_OK") and "CERT_FAIL" not in out, "T=2000 certificate CERT_OK (printed and corrected)")
    hdr, H = cc.load(main_cert)
    g, where, pairs = cc.check(hdr, H, "corrected")
    need(F(hdr["alpha"]) == F(9, 20) and F(hdr["rho"]) == F(67005787, 10**8) and hdr["T"] == 2000,
         "header: alpha 9/20, rho 67005787/10^8, T 2000")
    need(g < 0 and F(hdr["rho"]) < F(70109, 100000), "exact g = %s < 0 over %d pairs; rho 0.67005787 < 0.70109" % (g, pairs))

    print("== 3. supporting upper certificates")
    for c in ("certs/upper_a45_T1000_rho67006.txt.gz", "certs/upper_a45_T250_rho67078.txt.gz"):
        rc, out = run("check_cert.py", c, "both")
        need(rc == 0 and out.endswith("CERT_OK") and "CERT_FAIL" not in out, "%s CERT_OK" % c)

    print("== 4. lower policy certificate")
    lo_c = "release-assets/lower_a45_T1500_rho67005786.txt.gz"
    rc, out = run("check_policy.py", lo_c, "certs/lower_a45_T1500_rho67005786.pol.gz", "under")
    hdr_lo, _ = cc.load(lo_c)
    need(out.endswith("POLICY_GAIN_POSITIVE") and F(hdr_lo["rho"]) == F(67005786, 10**8) and F(hdr_lo["alpha"]) == F(9, 20),
         "REV(policy) > 67005786/10^8 (exact), so 0.67005786 < max REV < 0.67005787")

    print("== 5. negative controls (each must be rejected)")
    for c in ("certs/controls/NEG_dual_a45_T95_rho66.txt.gz", "certs/controls/NEG_tampered_a45_T250_rho67078.txt.gz"):
        rc, out = run("check_cert.py", c, "both")
        need(out.endswith("CERT_FAIL"), "%s rejected" % c)
    rc, out = run("check_policy.py", "certs/controls/NEG_pol_a45_T250_rho67045.txt.gz",
                  "certs/controls/NEG_pol_a45_T250_rho67045.pol.gz", "corrected")
    need(out.endswith("POLICY_GAIN_POSITIVE"), "rho 0.67045 at T=250 cannot be certified in the corrected N")

    print("== 6. erratum E2 exact identity")
    for al in (F(9, 20), F(19, 40)):
        need(exact_identity(al), "E[U; return] = q^d alpha d/(1-2 alpha), d = 1..60, alpha = %s" % al)

    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:   # a damaged or missing file is a FAIL, never a crash
        print("FAIL: %s: %s" % (type(e).__name__, e)); print("FAIL"); sys.exit(1)
