"""Updated Meta-Agent with LLM, Team Composer and Holonomy gate."""
import argparse
from pathlib import Path
import yaml
import numpy as np

from team_composer.composer import compose_team
from holonomy.gate import holonomy_ok, simple_trajectory_score
from llm.client import llm

def load_text(rel: str) -> str:
    return (Path(__file__).parent.parent / rel).read_text()

class VibeMetaAgent:
    def __init__(self, goal: str):
        self.goal = goal
        self.artifacts = {}
        self.trajectory = []  # embeddings for holonomy

    def _embed(self, text: str) -> np.ndarray:
        rng = np.random.default_rng(abs(hash(text)) % 2**32)
        return rng.normal(size=(8,))

    def run(self):
        print("=== Vibe Meta-Agent (extended) ===")
        print(f"Goal: {self.goal}\n")

        clarified = llm.complete(f"Clarify and restate this goal concisely:\n{self.goal}")
        self.artifacts["clarified_goal"] = clarified
        self.trajectory.append(self._embed(clarified))
        print("[Meta] Goal clarified via LLM.")

        prd = load_text("protocols/prd_template.md").replace("{{GOAL}}", self.goal)
        prd += "\n\n## LLM Refinement\n" + llm.complete("Expand the problem statement for this PRD.")
        self.artifacts["prd"] = prd
        print("[Meta] PRD drafted and refined.")

        team_info = compose_team(self.goal)
        self.artifacts["team"] = team_info
        print(f"[Meta] Team: {team_info['preset']['roles']} ({team_info['reason']})")

        print("[Meta] Directing subagents…")
        for role in team_info["preset"]["roles"]:
            out = llm.complete(f"Act as {role}. Produce a short deliverable for: {self.goal}")
            self.artifacts[f"output_{role}"] = out
            self.trajectory.append(self._embed(out))
            print(f"  → {role} delivered")

        # Holonomy gate
        score = simple_trajectory_score(self.trajectory)
        ok = holonomy_ok(self.trajectory)
        self.artifacts["holonomy_score"] = score
        print(f"[Meta] Holonomy score: {score:.2f} → {'OK' if ok else 'AT RISK'}")

        self.artifacts["acceptance"] = load_text("protocols/acceptance_template.md").replace("{{GOAL}}", self.goal)
        self.artifacts["compliance"] = load_text("protocols/compliance_template.md").replace("{{GOAL}}", self.goal)
        print("[Meta] Protocols generated.")

        print("\n=== Cycle complete ===")
        print("Artifacts:", list(self.artifacts.keys()))

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--goal", required=True)
    args = p.parse_args()
    VibeMetaAgent(args.goal).run()

if __name__ == "__main__":
    main()
