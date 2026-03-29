#!/usr/bin/env python3
"""queue_sim - M/M/1 and M/M/c queueing system simulator."""
import sys, json, math, random, heapq

class MMcQueue:
    def __init__(self, arrival_rate, service_rate, servers=1, seed=42):
        self.lam = arrival_rate; self.mu = service_rate; self.c = servers
        self.rng = random.Random(seed)
    
    def simulate(self, n_customers=10000):
        arrivals = []; t = 0
        for _ in range(n_customers):
            t += self.rng.expovariate(self.lam); arrivals.append(t)
        server_free = [0.0] * self.c
        waits = []; services = []
        for arr in arrivals:
            earliest = min(server_free); s = server_free.index(earliest)
            start = max(arr, earliest)
            svc = self.rng.expovariate(self.mu)
            end = start + svc
            server_free[s] = end
            waits.append(start - arr); services.append(svc)
        return {"avg_wait": sum(waits)/len(waits), "avg_service": sum(services)/len(services),
                "avg_total": sum(w+s for w,s in zip(waits,services))/len(waits),
                "max_wait": max(waits), "utilization": sum(s for s in services)/(arrivals[-1]*self.c)}
    
    def theoretical_mm1(self):
        rho = self.lam / self.mu
        if rho >= 1: return {"stable": False}
        Lq = rho**2 / (1-rho); Wq = Lq / self.lam
        W = Wq + 1/self.mu; L = self.lam * W
        return {"rho": round(rho,3), "Lq": round(Lq,3), "Wq": round(Wq,4), "W": round(W,4), "L": round(L,3)}

def main():
    print("Queueing simulation demo\n")
    for lam, mu, c in [(4,5,1),(8,5,2),(9,5,2),(4,5,3)]:
        q = MMcQueue(lam, mu, c)
        r = q.simulate(5000)
        print(f"  M/M/{c} (λ={lam},μ={mu}): wait={r['avg_wait']:.3f}, util={r['utilization']:.2f}")
    # Compare simulation vs theory
    q = MMcQueue(3, 5, 1)
    sim = q.simulate(50000)
    theory = q.theoretical_mm1()
    print(f"\n  M/M/1 (λ=3,μ=5) theory vs sim:")
    print(f"    Wq: {theory['Wq']:.4f} vs {sim['avg_wait']:.4f}")
    print(f"    ρ:  {theory['rho']:.3f} vs {sim['utilization']:.3f}")

if __name__ == "__main__":
    main()
