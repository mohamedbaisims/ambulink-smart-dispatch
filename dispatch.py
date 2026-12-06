"""Simulation pédagogique sur une carte fictive (km, minutes)."""
import csv
import math
from pathlib import Path
from dataclasses import dataclass

ROOT = Path(__file__).resolve().parent
SPEED = 40  # km/h
SERVICE = 18  # minutes après arrivée; intervention simplifiée

@dataclass(frozen=True)
class Ambulance:
    id: str
    x: float
    y: float

@dataclass(frozen=True)
class Call:
    id: str
    x: float
    y: float
    minute: float
    priorite: int  # 3 = haute, 1 = basse (fictif)

@dataclass(frozen=True)
class Mission:
    ambulance: str
    appel: str
    x0: float
    y0: float
    x: float
    y: float
    depart: float
    arrivee: float
    fin: float
    reponse: float
    distance: float
    priorite: int

def load():
    with (ROOT/'data/ambulances.csv').open() as f:
        fleet = [Ambulance(r['id'], float(r['x']), float(r['y'])) for r in csv.DictReader(f)]
    with (ROOT/'data/appels.csv').open() as f:
        calls = [Call(r['id'], float(r['x']), float(r['y']), float(r['minute']), int(r['priorite'])) for r in csv.DictReader(f)]
    return fleet, calls

def initial(fleet):
    return tuple((a.x, a.y, 0.) for a in fleet)

def assign(fleet, states, i, c):
    x, y, free = states[i]
    d = math.hypot(c.x-x, c.y-y)
    start = max(c.minute, free)
    arrival = start + d*60/SPEED
    end = arrival + SERVICE
    m = Mission(fleet[i].id,c.id,x,y,c.x,c.y,start,arrival,end,arrival-c.minute,d,c.priorite)
    updated = list(states)
    updated[i] = (c.x,c.y,end)
    return tuple(updated), m

def baseline(fleet, calls):
    states = initial(fleet)
    result = []
    for c in sorted(calls, key=lambda c:(c.minute,c.id)):
        states,m = min((assign(fleet,states,i,c) for i in range(len(fleet))), key=lambda pair:(pair[1].arrivee,pair[1].ambulance))
        result.append(m)
    return result

def optimize(fleet, calls, width=500):
    """Beam search: candidats partiels, ordonnancement priorité puis arrivée.
    Garde les width meilleurs coûts cumulés; pas de garantie d'optimalité.
    Tous les appels du scénario sont connus à t=0.
    """
    ordered = sorted(calls, key=lambda c:(c.minute,-c.priorite,c.id))
    beam = [(0.,initial(fleet),())]
    for c in ordered:
        candidates = []
        for cost,states,missions in beam:
            for i in range(len(fleet)):
                new,m = assign(fleet,states,i,c)
                candidates.append((cost+c.priorite*m.reponse,new,missions+(m,)))
        beam = sorted(candidates,key=lambda v:v[0])[:width]
    best = list(beam[0][2])
    # Garder la référence si son coût est meilleur.
    reference = baseline(fleet,calls)
    return min([best,reference],key=lambda ms:sum(m.priorite*m.reponse for m in ms))

def metrics(ms):
    n = len(ms)
    return dict(appels=n, moyenne=sum(m.reponse for m in ms)/n,
                maximum=max(m.reponse for m in ms),
                haute_priorite=sum(m.reponse for m in ms if m.priorite==3)/sum(m.priorite==3 for m in ms),
                ponderee=sum(m.priorite*m.reponse for m in ms)/sum(m.priorite for m in ms),
                distance=sum(m.distance for m in ms))
