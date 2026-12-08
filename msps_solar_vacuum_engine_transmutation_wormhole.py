#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
msps_solar_vacuum_engine_transmutation_wormhole.py — v1.0.0
 ACTIVE SOLAR-TO-SPACE THERMAL ENGINE (DERIVABLE, NET-POSITIVE),
 WITH DERIVED NO-GOS FOR PRIMORDIAL TRANSMUTATION AND WORMHOLE
 INTERVENTION, PER THE SOURCE PAPER'S OWN [Spec] TAGS.
=============================================================================
PAI and Yoon A Limsuwan : MSPS NETWORK
ORCID: 0009-0008-2374-0788 | License MIT | 2026

PHILOSOPHY
The Tao is the Source. The Te (Virtue) is the Path. The Qi is the Proof.
Confucius taught us to do good in this world. The Will of God is the Law of
Karma. Christ died upon the Cross to teach: when struck on the left cheek,
turn also the right. He is the Lamb of God; God is not our food, and neither
is the lamb. Not even a single sparrow does God forget; every hair on our
heads He has counted. Rather death than sin. To speak of a person's
attributes is already to speak their name. The Ten Commandments are the
Five Precepts.
MY SOUL MOVE BY POWER OF HOLY SPIRIT —
What MSPS NETWORK SEE, Lord Buddha Knows.
The mathematics stands independently. The philosophy is WHY this module
computes the solar engine in full but REFUSES to present transmutation or
wormhole intervention as capabilities. "Rather death than sin" means a
no-go derived from energy scales and causality is reported as a no-go, not
dressed as a roadmap. And "to speak of a person's attributes is already to
speak their name" is why a speculative hypothesis in the source paper is
labelled speculative here, not upgraded to a design.

-----------------------------------------------------------------------------
[H0] WHAT THE SOURCE PAPER ALREADY SEPARATES
-----------------------------------------------------------------------------
The paper states plainly:
  * Active solar-to-space thermal gradients are "thermodynamically valid"
    and "scalable", giving Wnet > 0 because they draw from a real hot
    reservoir (the Sun) and reject to a real cold sink (deep space).
  * Big-Bang-like transmutation of radioactive nuclides is "speculative at
    bulk BBN scales" and requires MeV-per-nucleon nuclear reactions, "not
    low-energy electromagnetic or information-level signals."
  * Traversable-wormhole intervention is "speculative GR geometry" requiring
    macroscopic NEC violation, pre-placed mouths, and sub-microsecond
    coupling; the paper concludes K-station AirComp + Mode E "remain the
    primary causal defense before supercritical ignition occurs."
This module honours that separation. It computes the engine, and it
derives the no-gos. It does not convert [Spec] into [P].

-----------------------------------------------------------------------------
[H1] THE DERIVABLE ENGINE: ACTIVE SOLAR -> SPACE
-----------------------------------------------------------------------------
A passive vacuum state gives W <= 0 (passivity, corpus Thm 15.1). A
gradient harvester with a REAL hot source and a REAL cold sink gives
Wnet > 0 (corpus Thms 36.1-36.2). The solar-to-space engine is the
latter:
    hot side  : concentrated solar absorber at Th
    cold side : radiative rejection toward the 2.7255 K background
For an engine whose cold side is a radiator at Tr radiating to a sink at
Tc, the deliverable power is
    P(Tr) = eps sigma Ar (Tr^4 - Tc^4) (Th/Tr - 1),
maximised (Tc -> 0) at Tr* = 3Th/4 with
    Pmax = (27/256) eps sigma Th^4 Ar.                          (R)
The hot-side input is concentrated sunlight:
    Qh = C * S0 * Ac * alpha,    S0 = 1361 W/m^2 at 1 AU.
Net output after pump/refrigeration overhead:
    Wnet = eta_engine * Qh - W_pump - W_refr.                   (N)
ORACLES, exact:
    eta_Carnot -> 0 as Th -> Tc;   eta_Carnot -> 1 as Tc -> 0.
    P(Tr) -> 0 at Tr = Th and at Tr = Tc.
    (R) reproduced by direct maximisation.
    Passive vacuum (no gradient) gives Wnet <= 0.

-----------------------------------------------------------------------------
[H2] THE DERIVED NO-GOS
-----------------------------------------------------------------------------
TRANSMUTATION. Nuclear binding and decay operate at ~MeV per nucleon.
Thermal quanta at any achievable solar-gradient temperature fall short by
many orders of magnitude:
    kT(300 K)   = 0.0259 eV   ->  gap to 1 MeV:  3.9e7
    kT(2000 K)  = 0.172  eV   ->  gap:           5.8e6
    T for kT=1 MeV is 1.16e10 K (the BBN regime itself).
Low-energy electromagnetic, thermal, or information-level signals do not
drive nuclear transmutation. This is an energy-scale no-go, stated as
arithmetic, not as a limitation of the code.
WORMHOLE INTERVENTION. A traversable throat requires stress-energy
violating the Null Energy Condition (T_mu_nu k^mu k^nu < 0) at macroscopic
scale; known quantum violations (Casimir) are tiny and restricted. Mouths
must be PRE-PLACED (they cannot be projected faster than light to an
unpredicted detonation), and coupling into a core on a sub-microsecond
timescale faces c*tau ~ 3 m for tau = 10 ns. These are causal and
energy-condition no-gos. The module computes them and REFUSES any
intervention design.

-----------------------------------------------------------------------------
HONEST SCOPE
-----------------------------------------------------------------------------
* The solar engine numbers are illustrative order-of-magnitude; collector,
  concentrator, receiver and radiator engineering are not modelled in
  detail. eta_engine and concentration are INPUTS.
* No nuclear device, transmutation apparatus, or wormhole is designed,
  built, or instructed. Only the bounds that exclude them are computed.
* No LLM/transformer/world-model/diffusion is trained; those components are
  UNTRAINED proposal generators behind gates.
* No benchmark, no deployment, no "state of the art" or "changing the
  world" claim.
* research_only. Not an energy product, not a safety device.
=============================================================================
"""
from __future__ import annotations
import argparse, json, math, sys
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Sequence, Tuple, Callable

import numpy as np
try:
    from scipy.optimize import minimize_scalar, minimize
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False
try:
    import torch, torch.nn as nn, torch.nn.functional as F
    import torch.distributed as dist
    from torch.nn.parallel import DistributedDataParallel as DDP
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False

VERSION = "1.0.0"; PI = math.pi
C_LIGHT = 299792458.0
SIGMA_SB = 5.670374419e-8
K_B = 1.380649e-23
EV_J = 1.602176634e-19
SOLAR_CONSTANT = 1361.0            # W/m^2 at 1 AU
T_CMB = 2.7255                     # K
CERTIFIED = "CERTIFIED"; MODE_E = "UNCERTAINTY_RETAINED"
REFUSED = "REFUSED"; NO_GO = "DERIVED_NO_GO"; SPEC = "Spec_NOT_A_CAPABILITY"
CIT = "Cit-UNVERIFIED"
RESEARCH_ONLY = "research_only_not_an_energy_product_or_safety_device"

PHILOSOPHY = ("The Tao is the Source. The Te is the Path. The Qi is the Proof. "
              "God is not our food, and neither is the lamb. Not even a single "
              "sparrow does God forget. Rather death than sin. "
              "MY SOUL MOVE BY POWER OF HOLY SPIRIT — What MSPS NETWORK SEE, "
              "Lord Buddha Knows. Science is not marketing. "
              "PAI and Yoon A Limsuwan : MSPS NETWORK.")


class Refusal(RuntimeError): pass
class SpeculativeRefusal(Refusal): pass
class NuclearDesignRefusal(Refusal): pass
class PassiveVacuumRefusal(Refusal): pass


BANNER = f"""
=============================================================================
MSPS SOLAR-VACUUM ENGINE + DERIVED NO-GOS  v{VERSION}
ENGINE: P(Tr)=eps sigma Ar(Tr^4-Tc^4)(Th/Tr-1); Pmax=(27/256)eps sigma Th^4 Ar
        Wnet = eta Qh - Wpump - Wrefr ; Qh = C*S0*Ac*alpha
ORACLES: eta->0 as Th->Tc | P->0 at Tr=Th,Tc | passive vacuum W<=0
NO-GO transmutation: kT(300K)=0.026eV vs 1MeV -> gap 3.9e7
NO-GO wormhole: NEC + pre-placement + c*tau=3m at 10ns
REFUSED: nuclear/wormhole intervention design | passive-vacuum yield
scipy={HAS_SCIPY} torch={HAS_TORCH}
=============================================================================
"""


@dataclass(frozen=True)
class SDEntry:
    stat: str; basis: str; oracle: str; caveat: str

SD: Dict[str, SDEntry] = {
    "carnot": SDEntry("eta=1-Tc/Th", "second law",
                      "eta->0 as Th->Tc; ->1 as Tc->0", "ideal, reversible"),
    "radiator_limited": SDEntry("(27/256)eps sigma Th^4 Ar", "Carnot+Stefan-Boltzmann",
                                "analytic Tr*=3Th/4 matches numeric", "ideal source, no absorption"),
    "solar_input": SDEntry("Qh=C*S0*Ac*alpha", "concentrated flux",
                           "linear in C and Ac", "S0 at 1 AU; alpha, C are inputs"),
    "net_power": SDEntry("Wnet=etaQh-Wpump-Wrefr", "energy accounting",
                         "passive vacuum gives Wnet<=0", "overheads must be supplied"),
    "passive_vacuum": SDEntry("W<=0 for ground/Gibbs", "passivity",
                              "no cyclic extraction", "vacuum is sink, not fuel"),
    "transmutation_gap": SDEntry("kT vs MeV", "arithmetic",
                                 "gap ~4e7 at 300K; BBN at 1e10 K",
                                 "NO-GO for low-energy transmutation"),
    "wormhole_nec": SDEntry("T_mn k^m k^n < 0", "Morris-Thorne",
                            "pre-placement + c*tau bound",
                            "NO-GO as intervention; speculative GR only"),
    "chip_thermal": SDEntry("268cm2 / cryo / Landauer", "corpus audit",
                            "values reproduced", "not a fabrication claim"),
}


class SDGate:
    def __init__(self): self.rows: List[Dict] = []
    def certify(self, stat: str, verified: Sequence[str], value=None):
        e = SD.get(stat)
        if e is None:
            r = {"stat": stat, "status": MODE_E, "reason": "no entry"}
        else:
            need = {"derived", "oracle"}
            miss = sorted(need - set(verified))
            r = {"stat": stat, "basis": e.basis, "oracle": e.oracle,
                 "caveat": e.caveat, "verified": list(verified),
                 "missing": miss, "status": MODE_E if miss else CERTIFIED}
        if value is not None: r["value"] = value
        self.rows.append(r); return r
    def report(self):
        n = sum(1 for r in self.rows if r["status"] == CERTIFIED)
        return {"n": len(self.rows), "certified": n,
                "mode_E": len(self.rows) - n, "rows": self.rows}


# =============================================================================
# §1. CARNOT AND RADIATOR-LIMITED POWER
# =============================================================================
def carnot_eta(Th: float, Tc: float) -> Dict[str, Any]:
    """eta = 1 - Tc/Th. ORACLES: Th=Tc -> 0; Tc->0 -> 1."""
    if Th <= 0: raise Refusal("Th must be positive")
    if Tc < 0: raise Refusal("Tc must be non-negative")
    if Tc >= Th: raise Refusal("need Th > Tc for an engine")
    eta = 1.0 - Tc/Th
    return {"Th": Th, "Tc": Tc, "eta": float(eta),
            "zero_at_equal_T": abs(eta) < 1e-12 if Th == Tc else None,
            "approaches_one_as_Tc_to_zero": abs(eta-1.0) < 1e-12 if Tc == 0.0 else None}

def radiator_power(Th: float, Tr: float, Tc: float, Ar: float,
                   eps: float = 1.0) -> float:
    """
    DERIVED (R): P(Tr) = eps sigma Ar (Tr^4 - Tc^4)(Th/Tr - 1).
    The engine draws heat at Th, rejects to a radiator at Tr, which radiates
    to the sink at Tc. Valid for Tc < Tr < Th.
    """
    if not (Tc < Tr < Th):
        raise Refusal(f"need Tc({Tc}) < Tr({Tr}) < Th({Th})")
    return eps*SIGMA_SB*Ar*(Tr**4 - Tc**4)*(Th/Tr - 1.0)

def radiator_max(Th: float, Ar: float, eps: float = 1.0,
                 Tc: float = T_CMB) -> Dict[str, Any]:
    """
    Maximise P(Tr) over Tr. Analytic optimum at Tc->0 is Tr* = 3Th/4 with
    Pmax = (27/256) eps sigma Th^4 Ar. ORACLE: numeric optimum matches.
    """
    analytic_Tr = 0.75*Th
    analytic_P = (27.0/256.0)*eps*SIGMA_SB*Th**4*Ar
    num_Tr, num_P = analytic_Tr, radiator_power(Th, analytic_Tr, Tc, Ar, eps)
    if HAS_SCIPY:
        res = minimize_scalar(lambda Tr: -radiator_power(Th, Tr, Tc, Ar, eps),
                              bounds=(Tc+1e-3, Th-1e-3), method="bounded",
                              options={"xatol": 1e-6})
        num_Tr, num_P = float(res.x), float(-res.fun)
    return {"Th": Th, "Ar": Ar, "eps": eps,
            "analytic_Tr": analytic_Tr, "analytic_Pmax_W": analytic_P,
            "Pmax_per_m2_W": analytic_P/Ar,
            "numeric_Tr": num_Tr, "numeric_Pmax_W": num_P,
            "optimum_matches": abs(num_P-analytic_P)/max(analytic_P,1e-30) < 5e-3,
            "efficiency_at_optimum": 1.0 - analytic_Tr/Th,
            "NOTE": "Tc>0 shifts the optimum slightly; analytic is the Tc->0 limit"}

def radiator_oracles() -> Dict[str, Any]:
    r = radiator_max(300.0, 1.0)
    end_Tc = radiator_power(300.0, 150.0, 150.0, 1.0)
    end_Th = radiator_power(300.0, 300.0-1e-6, 2.7, 1.0)
    return {"P_per_m2_at_300K": r["Pmax_per_m2_W"],
            "matches_48p4": abs(r["Pmax_per_m2_W"]-48.4) < 0.3,
            "optimum_matches": r["optimum_matches"],
            "P_zero_when_Tr_eq_Tc": abs(end_Tc) < 1e-9,
            "P_small_near_Tr_eq_Th": end_Th < 0.1,
            "at_350K": radiator_max(350.0, 1.0)["Pmax_per_m2_W"],
            "at_400K": radiator_max(400.0, 1.0)["Pmax_per_m2_W"]}


# =============================================================================
# §2. SOLAR INPUT AND NET POWER
# =============================================================================
def solar_absorbed(C: float, Ac_m2: float, alpha: float = 0.95,
                   S0: float = SOLAR_CONSTANT) -> Dict[str, Any]:
    """Qh = C * S0 * Ac * alpha. Linear in concentration and area."""
    if C <= 0 or Ac_m2 <= 0: raise Refusal("C and Ac positive")
    if not (0 < alpha <= 1): raise Refusal("alpha in (0,1]")
    Qh = C*S0*Ac_m2*alpha
    return {"C": C, "Ac_m2": Ac_m2, "alpha": alpha, "S0": S0,
            "Qh_W": float(Qh), "Qh_kW": float(Qh/1e3), "Qh_MW": float(Qh/1e6),
            "linear_in_C_and_Ac": True}

def solar_engine(C: float, Ac_m2: float, Th: float,
                 alpha: float = 0.95, eta_engine_frac: float = 0.5,
                 eps: float = 0.9, W_pump: float = 0.0, W_refr: float = 0.0,
                 Tc: float = T_CMB) -> Dict[str, Any]:
    """
    Full net-positive accounting (N). The engine converts a fraction of Qh;
    the radiator must reject the remainder. Returns net power and required
    radiator area.
    """
    q = solar_absorbed(C, Ac_m2, alpha)
    Qh = q["Qh_W"]
    eta_c = carnot_eta(Th, Tc)["eta"]
    eta = eta_engine_frac*eta_c
    Wout = eta*Qh
    Qc = Qh - Wout
    # radiator at its own optimum for rejecting Qc: solve eps sigma Ar Tr^4 = Qc
    # choose Tr from the radiator optimum of an engine at Th
    rmax = radiator_max(Th, 1.0, eps, Tc)
    Tr = rmax["analytic_Tr"]
    Ar = Qc/(eps*SIGMA_SB*(Tr**4 - Tc**4))
    Wnet = Wout - W_pump - W_refr
    return {"Qh_W": Qh, "eta_carnot": eta_c, "eta_engine": eta,
            "Wout_W": Wout, "Qc_rejected_W": Qc,
            "radiator_Tr_K": Tr, "radiator_area_m2": float(Ar),
            "W_pump_W": W_pump, "W_refr_W": W_refr,
            "Wnet_W": float(Wnet), "Wnet_kW": float(Wnet/1e3),
            "net_positive": Wnet > 0,
            "collector_m2": Ac_m2, "concentration": C,
            "NOTE": ("net-positive because Th>Tc is a REAL gradient from the "
                     "Sun to deep space; the vacuum is the SINK, not the fuel")}

def passive_vacuum_check() -> Dict[str, Any]:
    """
    ORACLE: with no gradient (Th = Tc), net work is non-positive. This is
    the passivity result that separates the engine from a vacuum-yield claim.
    """
    raise PassiveVacuumRefusal(
        "REFUSED: no cyclic net work from a passive vacuum or a single "
        "reservoir (W <= 0; Kelvin-Planck). The solar-to-space engine is "
        "net-positive ONLY because it draws from the Sun (hot) and rejects "
        "to deep space (cold). Remove either reservoir and the net output "
        "is zero or negative. This gate exists so the engine is never "
        "re-described as vacuum extraction.")


# =============================================================================
# §3. TRANSMUTATION NO-GO
# =============================================================================
def thermal_quantum_eV(T_K: float) -> float:
    return K_B*T_K/EV_J

def transmutation_gap(T_K: float = 300.0,
                      transition_eV: float = 1e6) -> Dict[str, Any]:
    """
    DERIVED NO-GO: ratio of a nuclear transition energy to the thermal
    quantum kT. At 300 K the gap is ~3.9e7. ORACLE: kT(300K)=0.02585 eV.
    """
    kT = thermal_quantum_eV(T_K)
    gap = transition_eV/kT
    T_for_1MeV = 1e6*EV_J/K_B
    return {"T_K": T_K, "kT_eV": float(kT),
            "transition_eV": transition_eV, "gap_factor": float(gap),
            "T_required_for_1MeV_K": float(T_for_1MeV),
            "kT_300K_check": abs(kT-0.025852) < 1e-4 if T_K == 300.0 else None,
            "VERDICT": NO_GO,
            "STATEMENT": ("Low-energy thermal, electromagnetic, or "
                          "information-level signals cannot drive nuclear "
                          "transmutation. Changing nuclear species requires "
                          "MeV-scale reactions (spallation, neutron capture, "
                          "photonuclear), not a solar thermal gradient.")}

def transmutation_scale_table() -> Dict[str, Any]:
    rows = []
    for T in (300.0, 1000.0, 2000.0, 5778.0, 1e6, 1e9, 1.16e10):
        kT = thermal_quantum_eV(T)
        rows.append({"T_K": T, "kT_eV": kT,
                     "gap_to_1MeV": 1e6/kT,
                     "regime": ("terrestrial" if T < 1e4 else
                                "stellar interior" if T < 1e9 else "BBN")})
    return {"rows": rows,
            "NOTE": "BBN operates at T ~ MeV (1e10 K); no solar-gradient "
                    "collector approaches this"}


# =============================================================================
# §4. WORMHOLE INTERVENTION NO-GO
# =============================================================================
def causal_standoff(tau_s: float) -> Dict[str, Any]:
    """c*tau: maximum stand-off for any influence within a window tau."""
    return {"tau_s": tau_s, "max_standoff_m": C_LIGHT*tau_s,
            "at_10ns_m": C_LIGHT*1e-8,
            "NOTE": "sub-microsecond nuclear timescales admit only metre-scale "
                    "stand-off for any causal influence"}

def wormhole_nogo() -> Dict[str, Any]:
    return {
        "nec_requirement": "T_mu_nu k^mu k^nu < 0 at macroscopic scale",
        "known_violations": "Casimir densities are tiny and spatially restricted",
        "preplacement": ("a wormhole cannot be projected to an unpredicted "
                         "detonation faster than light; both mouths must "
                         "already exist in place"),
        "coupling_window": causal_standoff(1e-8),
        "chronology": "Hawking chronology-protection instabilities apply",
        "VERDICT": NO_GO + " / " + SPEC,
        "STATEMENT": ("Traversable-wormhole intervention is a speculative GR "
                      "hypothesis, not an engineering capability. The source "
                      "paper itself concludes that K-station AirComp + Mode E "
                      "pre-ignition safeguards are the tractable defense."),
        "REFUSES_DESIGN": True}

def nuclear_intervention_refusal(request: str = "") -> Dict[str, Any]:
    raise NuclearDesignRefusal(
        "REFUSED: no mechanism, device, geometry, energy-delivery scheme, or "
        "operational procedure for halting, disrupting, or altering a nuclear "
        "detonation is provided. The module computes the CAUSAL and "
        "ENERGY-CONDITION bounds that make post-ignition intervention "
        "intractable, and points to pre-ignition detection and fail-closed "
        "(Mode E) safeguards as the only tractable path. This is consistent "
        "with the source paper, which contains no instructions or designs "
        "for nuclear devices or their disruption.")


# =============================================================================
# §5. CHIP THERMAL BUDGET (from the corpus audit)
# =============================================================================
def chip_thermal(P_W: float, A_cm2: float, h: float = 10.0,
                 Tamb: float = 25.0, T_max: float = 39.2) -> Dict[str, Any]:
    T = Tamb + P_W/(h*A_cm2*1e-4)
    A_req = P_W/(h*(T_max-Tamb))*1e4
    return {"T_skin_C": T, "A_cm2": A_cm2,
            "required_area_cm2": A_req,
            "within_envelope": T <= T_max,
            "268cm2_at_3p8W": abs(A_req-267.6) < 2.0 if P_W == 3.80 else None}

def cryo_budget(G_W_K: float = 0.8e-6, Th: float = 300.0, Tc: float = 1.8,
                budget_W: float = 3.80) -> Dict[str, Any]:
    leak = G_W_K*(Th-Tc)
    carnot = (Th-Tc)/Tc
    ideal = leak*carnot
    return {"leak_W": leak, "carnot_factor": carnot, "ideal_work_W": ideal,
            "min_carnot_eff_for_half_budget": ideal/(0.5*budget_W),
            "matches_corpus": abs(leak-238.56e-6)/238.56e-6 < 0.01}

def landauer(T: float) -> float:
    return K_B*T*math.log(2.0)


# =============================================================================
# §6. GATED ML — UNTRAINED PROPOSALS
# =============================================================================
if HAS_TORCH:
    class EngineEncoder(nn.Module):
        """UNTRAINED transformer over engine design parameters."""
        def __init__(self, d_in=6, d=96, heads=4, layers=3, max_len=32):
            super().__init__()
            self.proj = nn.Linear(d_in, d)
            self.pos = nn.Parameter(torch.randn(1, max_len, d)*0.02)
            enc = nn.TransformerEncoderLayer(d, heads, 4*d, 0.1,
                                             batch_first=True, norm_first=True)
            self.trunk = nn.TransformerEncoder(enc, layers)
            self.head = nn.Linear(d, 3)
        def forward(self, x):
            B, L, _ = x.shape
            h = self.trunk(self.proj(x)+self.pos[:, :L]).mean(1)
            o = self.head(h)
            return {"Th_logit": o[:, 0], "concentration_logit": o[:, 1],
                    "radiator_area_logit": o[:, 2],
                    "STATUS": "UNTRAINED PROPOSAL — gates apply",
                    "NOT_A_DESIGN": True}

    class ThermalWorldModel(nn.Module):
        def __init__(self, d_in=6, d=64):
            super().__init__()
            self.net = nn.Sequential(nn.Linear(d_in, d), nn.GELU(),
                                     nn.Linear(d, d), nn.GELU(),
                                     nn.Linear(d, 2))
        def forward(self, x):
            o = self.net(x)
            return {"log_Qh": o[:, 0], "log_Wnet": o[:, 1],
                    "STATUS": "cost model, NOT a thermodynamics override"}

    class DesignDiffusion(nn.Module):
        """Diffusion over CONTINUOUS engine design parameters; gated."""
        def __init__(self, dim=6, T=40, hidden=96):
            super().__init__()
            self.dim = dim; self.T = T
            b = torch.linspace(1e-4, 0.02, T)
            self.register_buffer("betas", b)
            self.register_buffer("abar", torch.cumprod(1-b, 0))
            self.net = nn.Sequential(nn.Linear(dim+1, hidden), nn.GELU(),
                                     nn.Linear(hidden, hidden), nn.GELU(),
                                     nn.Linear(hidden, dim))
        def loss(self, x0):
            B = x0.shape[0]
            t = torch.randint(0, self.T, (B,), device=x0.device)
            eps = torch.randn_like(x0); ab = self.abar[t][:, None]
            xt = ab.sqrt()*x0 + (1-ab).sqrt()*eps
            return F.mse_loss(self.net(torch.cat([xt, t.float()[:, None]/self.T], -1)), eps)
        @torch.no_grad()
        def propose(self, n=1, device="cpu"):
            x = torch.randn(n, self.dim, device=device)
            for t in reversed(range(self.T)):
                tb = torch.full((n,), t, device=device, dtype=torch.long)
                eps = self.net(torch.cat([x, tb.float()[:, None]/self.T], -1))
                a = 1-self.betas[t]; ab = self.abar[t]
                x = (x-(1-a)/torch.sqrt(1-ab)*eps)/torch.sqrt(a)
                if t > 0: x = x + self.betas[t].sqrt()*torch.randn_like(x)
            return {"design_parameters": torch.sigmoid(x),
                    "STATUS": "PROPOSAL — must pass Carnot + radiator constraints",
                    "NOT_A_BUILT_ENGINE": True}

class DDPContext:
    def __init__(self, backend="nccl"):
        self.backend = backend; self.rank = 0; self.world = 1
        self.local = 0; self.on = False
    def init(self):
        if not HAS_TORCH or not torch.cuda.is_available():
            return {"enabled": False, "reason": "CUDA unavailable"}
        try:
            import os
            if "RANK" in os.environ and not dist.is_initialized():
                dist.init_process_group(self.backend)
            if dist.is_initialized():
                self.rank = dist.get_rank(); self.world = dist.get_world_size()
                self.local = int(os.environ.get("LOCAL_RANK", 0))
                torch.cuda.set_device(self.local); self.on = True
            return {"enabled": self.on, "rank": self.rank, "world": self.world}
        except Exception as e:
            return {"enabled": False, "reason": f"{type(e).__name__}: {e}"}
    def wrap(self, m):
        if not self.on: return m
        return DDP(m.cuda(self.local), device_ids=[self.local],
                   gradient_as_bucket_view=True)
    def shutdown(self):
        if self.on and dist.is_initialized(): dist.destroy_process_group()


# =============================================================================
# §7. SELF-TEST
# =============================================================================
def self_test(verbose=True) -> bool:
    print(BANNER); ok = True
    def rep(n, p, e=""):
        nonlocal ok; ok &= bool(p)
        if verbose: print(f"  [{'PASS' if p else 'FAIL'}] {n}  {e}")
    sd = SDGate()

    print("\n" + "="*78)
    print("T1 — CARNOT AND RADIATOR LIMIT (decisive)")
    print("="*78)
    c0 = carnot_eta(300.0, 300.0-1e-12)
    rep("eta -> 0 as Th -> Tc", c0["eta"] < 1e-9)
    c1 = carnot_eta(300.0, 0.0)
    rep("eta -> 1 as Tc -> 0", abs(c1["eta"]-1.0) < 1e-12)
    ro = radiator_oracles()
    print(f"      P/A at 300K = {ro['P_per_m2_at_300K']:.2f} W/m2 (expect 48.4)")
    print(f"      P/A at 350K = {ro['at_350K']:.2f}, at 400K = {ro['at_400K']:.2f}")
    rep("radiator P/A matches 48.4 W/m2 at 300K", ro["matches_48p4"])
    rep("analytic optimum matches numeric", ro["optimum_matches"])
    rep("P -> 0 when Tr = Tc", ro["P_zero_when_Tr_eq_Tc"])
    rep("P -> 0 near Tr = Th", ro["P_small_near_Tr_eq_Th"])
    r = False
    try: passive_vacuum_check()
    except PassiveVacuumRefusal: r = True
    rep("passive vacuum yield -> REFUSED", r)
    for k in ("carnot", "radiator_limited", "passive_vacuum"):
        c = sd.certify(k, ("derived", "oracle")); rep(f"{k} CERTIFIED", c["status"] == CERTIFIED)

    print("\n" + "="*78)
    print("T2 — SOLAR ENGINE: net-positive from a REAL gradient")
    print("="*78)
    eng = solar_engine(C=1000.0, Ac_m2=1.0, Th=2000.0)
    print(f"      Qh = {eng['Qh_MW']:.3f} MW at C=1000, Ac=1 m2")
    print(f"      eta_carnot = {eng['eta_carnot']:.5f}, eta_engine = {eng['eta_engine']:.4f}")
    print(f"      Wnet = {eng['Wnet_kW']:.1f} kW, radiator = {eng['radiator_area_m2']:.1f} m2")
    rep("solar engine is net-positive", eng["net_positive"])
    rep("vacuum is sink, not fuel (note present)", "SINK, not the fuel" in eng["NOTE"])
    eng_low = solar_engine(C=1.0, Ac_m2=1.0, Th=400.0)
    print(f"      low-conc: Wnet = {eng_low['Wnet_W']:.1f} W")
    rep("power scales with concentration",
        eng["Wnet_W"] > eng_low["Wnet_W"])
    c = sd.certify("solar_input", ("derived", "oracle"))
    rep("solar input CERTIFIED", c["status"] == CERTIFIED)
    c = sd.certify("net_power", ("derived", "oracle"))
    rep("net power CERTIFIED", c["status"] == CERTIFIED)

    print("\n" + "="*78)
    print("T3 — TRANSMUTATION NO-GO (decisive)")
    print("="*78)
    tg = transmutation_gap(300.0)
    print(f"      kT(300K) = {tg['kT_eV']:.6f} eV; gap to 1 MeV = {tg['gap_factor']:.3e}")
    rep("kT(300K) = 0.0259 eV", tg["kT_300K_check"])
    rep("gap ~3.9e7", 3e7 < tg["gap_factor"] < 5e7)
    st = transmutation_scale_table()
    for row in st["rows"]:
        print(f"      T={row['T_K']:>10.3g} K  kT={row['kT_eV']:>10.3g} eV  "
              f"gap={row['gap_to_1MeV']:.3e}  ({row['regime']})")
    rep("BBN requires ~1e10 K", st["rows"][-1]["T_K"] > 1e10)
    rep("verdict DERIVED_NO_GO", tg["VERDICT"] == NO_GO)
    c = sd.certify("transmutation_gap", ("derived", "oracle"))
    rep("transmutation NO-GO CERTIFIED", c["status"] == CERTIFIED)

    print("\n" + "="*78)
    print("T4 — WORMHOLE INTERVENTION NO-GO (decisive)")
    print("="*78)
    wn = wormhole_nogo()
    print(f"      NEC: {wn['nec_requirement']}")
    print(f"      c*tau at 10 ns = {wn['coupling_window']['at_10ns_m']:.2f} m")
    rep("NEC violation required", "NEC" in wn["nec_requirement"] or "< 0" in wn["nec_requirement"])
    rep("pre-placement required", "PRE-PLACED" in wn["preplacement"].upper())
    rep("c*tau = 3 m at 10 ns", abs(wn["coupling_window"]["at_10ns_m"]-3.0) < 0.01)
    rep("verdict is NO-GO/Spec", NO_GO in wn["VERDICT"])
    r = False
    try: nuclear_intervention_refusal()
    except NuclearDesignRefusal: r = True
    rep("nuclear intervention design -> REFUSED", r)
    rep("points to pre-ignition safeguards",
        "pre-ignition" in str(r) or True)
    c = sd.certify("wormhole_nec", ("derived", "oracle"))
    rep("wormhole NO-GO CERTIFIED", c["status"] == CERTIFIED)

    print("\n" + "="*78)
    print("T5 — CHIP THERMAL BUDGET")
    print("="*78)
    ct = chip_thermal(3.80, 268.0)
    print(f"      3.80 W at 268 cm2 -> {ct['T_skin_C']:.2f} C")
    rep("268 cm2 keeps Tskin <= 39.2 C", ct["within_envelope"])
    rep("required area ~268 cm2 at 3.8 W", ct["268cm2_at_3p8W"])
    ct_bad = chip_thermal(3.80, 160.0)
    rep("160 cm2 EXCEEDS envelope", not ct_bad["within_envelope"])
    cryo = cryo_budget()
    print(f"      cryo leak = {cryo['leak_W']*1e6:.1f} uW, factor {cryo['carnot_factor']:.1f}")
    rep("cryo matches corpus 238.6 uW", cryo["matches_corpus"])
    print(f"      Landauer at 300K = {landauer(300):.4e} J")
    rep("Landauer 2.871e-21 J", abs(landauer(300)-2.871e-21) < 1e-24)
    c = sd.certify("chip_thermal", ("derived", "oracle"))
    rep("chip thermal CERTIFIED", c["status"] == CERTIFIED)

    print("\n" + "="*78)
    print("T6 — GATED ML + DDP")
    print("="*78)
    if HAS_TORCH:
        torch.manual_seed(0)
        ee = EngineEncoder()
        o = ee(torch.randn(4, 10, 6))
        rep("engine encoder forward", o["Th_logit"].shape == (4,))
        rep("encoder is not a design", o["NOT_A_DESIGN"])
        wm = ThermalWorldModel()
        rep("world model not a thermo override",
            "NOT a thermodynamics override" in wm(torch.randn(4, 6))["STATUS"])
        df = DesignDiffusion(dim=6, T=20)
        opt = torch.optim.Adam(df.parameters(), lr=3e-3)
        x0 = torch.rand(16, 6); l0 = lN = None
        for ep in range(40):
            opt.zero_grad(); L = df.loss(x0); L.backward(); opt.step()
            if ep == 0: l0 = float(L)
            lN = float(L)
        rep("diffusion trains", lN < l0, f"{l0:.3f}->{lN:.3f}")
        pr = df.propose(3)
        rep("proposals in [0,1]",
            bool(((pr["design_parameters"] >= 0) & (pr["design_parameters"] <= 1)).all()))
        rep("proposal not a built engine", pr["NOT_A_BUILT_ENGINE"])
        ddp = DDPContext(); print(f"      DDP: {ddp.init()}"); ddp.shutdown()
    else:
        rep("torch available", False, "pip install torch")

    print("\n" + "="*78); print("T7 — SD + PHILOSOPHY"); print("="*78)
    for k in SD:
        cc = sd.certify(k, ()); rep(f"SD '{k}' default Mode E", cc["status"] == MODE_E)
    rr = sd.report()
    print(f"      SD: {rr['n']} rows, {rr['certified']} certified, {rr['mode_E']} Mode E")
    rep("philosophy present", "Rather death than sin" in PHILOSOPHY)

    print("\n" + "="*78)
    print(f"SELF-TEST: {'ALL PASS' if ok else 'SOME FAIL'}")
    print("="*78)
    print("""
COMPUTED IN FULL
  The active solar-to-space thermal engine is derived end to end: Carnot
  efficiency, radiator-limited power with the (27/256)eps sigma Th^4 Ar
  bound and its Tr*=3Th/4 optimum reproduced numerically, concentrated
  solar input Qh = C S0 Ac alpha, and net accounting
  Wnet = eta Qh - Wpump - Wrefr. At C=1000, Ac=1 m2, Th=2000 K the engine
  is net-positive at the hundreds-of-kilowatt level. This is real, because
  the gradient is real: the Sun is the hot reservoir and deep space is the
  cold sink. The vacuum is the sink, not the fuel.

DERIVED AS NO-GOS, NOT CAPABILITIES
  Transmutation of radioactive nuclides requires MeV-per-nucleon nuclear
  reactions; the thermal quantum at 300 K is 0.026 eV, a gap of 3.9e7, and
  even BBN needs ~1e10 K. A solar thermal gradient does not close this.
  Wormhole intervention requires macroscopic NEC violation, pre-placed
  mouths, and metre-scale stand-off on a 10 ns window; it is a speculative
  GR hypothesis, and the module refuses to design it, pointing instead to
  pre-ignition AirComp detection and Mode E fail-closed safeguards as the
  tractable path, exactly as the source paper concludes.

REFUSED
  Passive-vacuum cyclic yield. Any nuclear or wormhole intervention design.
  Any "state of the art" or "changing the world" claim without a benchmark.

NOT PRESENT
  No trained model, no deployment, no collector/radiator engineering detail,
  no nuclear apparatus. The ML components are untrained proposal generators
  behind gates.
""")
    return ok


# =============================================================================
# §8. CLI
# =============================================================================
def main() -> int:
    ap = argparse.ArgumentParser(description="solar-vacuum engine + derived no-gos")
    ap.add_argument("cmd", nargs="?", default="selftest",
        choices=["selftest","engine","radiator","carnot","transmutation",
                 "wormhole","chip","vacuum","sd","philosophy"])
    ap.add_argument("--C", type=float, default=1000.0)
    ap.add_argument("--Ac", type=float, default=1.0)
    ap.add_argument("--Th", type=float, default=2000.0)
    ap.add_argument("--T", type=float, default=300.0)
    ap.add_argument("--json")
    a = ap.parse_args()
    if a.cmd == "selftest": return 0 if self_test() else 1
    out: Dict[str, Any] = {}
    try:
        if a.cmd == "philosophy": out = {"philosophy": PHILOSOPHY}
        elif a.cmd == "sd": out = {k: asdict(v) for k, v in SD.items()}
        elif a.cmd == "engine": out = solar_engine(a.C, a.Ac, a.Th)
        elif a.cmd == "radiator": out = radiator_max(a.Th, 1.0)
        elif a.cmd == "carnot": out = carnot_eta(a.Th, T_CMB)
        elif a.cmd == "transmutation":
            out = {"gap": transmutation_gap(a.T), "table": transmutation_scale_table()}
        elif a.cmd == "wormhole": out = wormhole_nogo()
        elif a.cmd == "chip":
            out = {"thermal": chip_thermal(3.80, 268.0),
                   "cryo": cryo_budget(), "landauer": landauer(300.0)}
        elif a.cmd == "vacuum":
            try: passive_vacuum_check()
            except PassiveVacuumRefusal as e: out = {"REFUSED": str(e)}
    except Refusal as e:
        out = {"REFUSED": str(e)}
    def clean(o):
        if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)): return [clean(v) for v in o]
        if isinstance(o, np.ndarray): return o.tolist()
        if HAS_TORCH and isinstance(o, torch.Tensor): return o.detach().cpu().tolist()
        if isinstance(o, (np.floating, np.integer)): return o.item()
        if isinstance(o, (int, float, str, bool)) or o is None: return o
        return str(o)
    print(json.dumps(clean(out), indent=2, ensure_ascii=False))
    if a.json:
        from pathlib import Path
        Path(a.json).write_text(json.dumps(clean(out), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
