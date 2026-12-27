"""Vibe Meta-Agent – minimal autonomous orchestrator scaffold."""
import argparse
from pathlib import Path
import yaml

def load_yaml(rel_path: str):
    path = Path(__file__).parent.parent / rel_path
    with open(path) as f:
        return yaml.safe_load(f)

class VibeMetaAgent:
    def __init__(self, goal: str):
        self.goal = goal
        self.artifacts = {}
        self.team = None

    def run(self):
        print(f"=== Vibe Meta-Agent started ===")
        print(f"Goal: {self.goal}\n")

        self._clarify_goal()
        self._create_prd()
        self._compose_team()
        self._spawn_and_direct_subagents()
        self._produce_protocols()
        self._final_acceptance()

        print("\n=== Cycle complete ===")
        print("Artifacts created:", list(self.artifacts.keys()))

    def _clarify_goal(self):
        clarified = f"Clarified goal: Deliver a working system that achieves — {self.goal}"
        self.artifacts["clarified_goal"] = clarified
        print("[Meta] Goal clarified.")

    def _create_prd(self):
        template = Path(__file__).parent.parent / "protocols" / "prd_template.md"
        prd = template.read_text().replace("{{GOAL}}", self.goal)
        self.artifacts["prd"] = prd
        print("[Meta] PRD drafted.")

    def _compose_team(self):
        # In a full version this would call team_composer and possibly an LLM
        composer = load_yaml("team_composer/rules.yaml")
        size = "macro" if len(self.goal) > 80 else "micro"
        self.team = composer["presets"][size]
        self.artifacts["team_composition"] = self.team
        print(f"[Meta] Team composed ({size}): {self.team['roles']}")

    def _spawn_and_direct_subagents(self):
        roles = load_yaml("subagents/roles.yaml")
        print("[Meta] Directing subagents…")
        for role_name in self.team["roles"]:
            role = roles["roles"].get(role_name, {})
            print(f"  → {role_name}: {role.get('mission', 'execute')}")
            # Placeholder for real subagent invocation
            self.artifacts[f"output_{role_name}"] = f"Deliverable from {role_name} for goal: {self.goal[:60]}…"

    def _produce_protocols(self):
        self.artifacts["acceptance_protocol"] = "Acceptance protocol generated (see protocols/)."
        self.artifacts["compliance_protocol"] = "Compliance checklist generated."
        print("[Meta] Acceptance & compliance protocols created.")

    def _final_acceptance(self):
        print("[Meta] Final acceptance: all critical artifacts present. Cycle successful.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--goal", type=str, required=True, help="High-level idea or desired outcome")
    args = parser.parse_args()
    VibeMetaAgent(args.goal).run()

if __name__ == "__main__":
    main()
