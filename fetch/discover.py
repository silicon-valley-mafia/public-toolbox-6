#!/usr/bin/env python3
"""Match fetch/candidates.txt against fetch/available/{azl3,el9,f39}.txt -> fetch/DISCOVERY.md.

Source order per deb: Azure Linux 3.0 first, then AlmaLinux 9 + EPEL + CRB, then Fedora 39 (archive;
its glibc 2.38 equals Azure Linux 3.0's, so its binaries run there too)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
avail = {d: set((ROOT / "available" / f"{d}.txt").read_text().split()) for d in ("azl3", "el9", "f39")}
rows = []
for line in (ROOT / "candidates.txt").read_text().splitlines():
    if not line.strip() or line.lstrip().startswith("#"):
        continue
    s, deb, cands = [x.strip() for x in line.split("|", 2)]
    cands = cands.split()
    pick = {d: [c for c in cands if c in avail[d]] for d in avail}
    rows.append((s, deb, *(" ".join(pick[d]) or "-" for d in ("azl3", "el9", "f39"))))
n_azl = sum(r[2] != "-" for r in rows)
n_el9 = sum(r[2] == "-" and r[3] != "-" for r in rows)
n_f39 = sum(r[2] == "-" and r[3] == "-" and r[4] != "-" for r in rows)
none = [r for r in rows if r[2] == r[3] == r[4] == "-"]
out = [f"# RPM discovery\n",
       f"Available names: Azure Linux 3.0 {len(avail['azl3'])}, AlmaLinux 9 + EPEL + CRB {len(avail['el9'])}, Fedora 39 {len(avail['f39'])}.\n",
       f"Of {len(rows)} deb packages: {n_azl} found in Azure Linux 3.0, {n_el9} only in EL9, {n_f39} only in Fedora 39, {len(none)} in none.\n",
       "None: " + (", ".join(r[1] for r in none) or "-") + "\n",
       "| set | deb | Azure Linux 3.0 | AlmaLinux 9 / EPEL | Fedora 39 |", "|---|---|---|---|---|"]
out += ["| " + " | ".join(r) + " |" for r in rows]
(ROOT / "DISCOVERY.md").write_text("\n".join(out) + "\n")
print("\n".join(out[:3]))
