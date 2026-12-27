"""Team Composer that can consult an (external) chatbot when presets are insufficient."""
from pathlib import Path
import yaml
from llm.client import llm

def load_rules():
    path = Path(__file__).parent / "rules.yaml"
    with open(path) as f:
        return yaml.safe_load(f)

def compose_team(goal: str, domain_hints: str = "") -> dict:
    rules = load_rules()
    # Simple heuristic first
    if any(k in goal.lower() for k in ["invoice", "billing", "handwerker", "prototype", "mvp"]):
        preset = rules["presets"]["micro"]
        reason = "matched micro keywords"
    elif any(k in goal.lower() for k in ["compliance", "production", "regulated", "enterprise"]):
        preset = rules["presets"]["macro"]
        reason = "matched macro keywords"
    else:
        # Consult chatbot
        template = rules["chatbot_consultation"]["prompt_template"]
        prompt = template.replace("{{GOAL}}", goal).replace("{{DOMAIN}}", domain_hints or "general software")
        advice = llm.complete(prompt, system="You are a concise software team advisor.")
        preset = {
            "description": "chatbot-advised",
            "roles": ["planner", "coder", "reviewer"],  # fallback; real parse would extract from advice
            "notes": f"Chatbot advice received: {advice[:180]}…"
        }
        reason = "chatbot consultation"
    return {"preset": preset, "reason": reason}

if __name__ == "__main__":
    print(compose_team("Build a minimal invoice generator for German craftsmen"))
