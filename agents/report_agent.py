import os
from typing import List, Dict
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL   = os.getenv("OPENAI_MODEL","gpt-4o-mini")

def _format_sources(sources):
    return "\n".join(f"- {os.path.basename(p)}" for p,_,_ in sources) if sources else "- (no KB matches)"

def _template(anoms: List[Dict], sources) -> str:
    lines = ["# Revenue Ops Daily Report", ""]
    if not anoms:
        lines += ["No anomalies detected today across monitored channels. ✅", ""]
    else:
        lines += ["## Anomalies", ""]
        for a in anoms[:20]:
            lines.append(f"- **{a['date']}** | **{a['channel']}** | **{a['metric']}** = {a['value']:.4f} (z={a['zscore']:.2f})")
        lines.append("")
        lines += ["## Recommendations (from KB)", _format_sources(sources)]
    return "\n".join(lines)

def generate_report(anomalies: List[Dict], sources, query_hint: str = "revenue anomaly and yield optimization"):
    if OPENAI_API_KEY:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=OPENAI_API_KEY)
            context = "\n\n".join(doc for _,doc,_ in sources) if sources else "(no kb)"
            bullet_anoms = "\n".join(f"- {a['date']} | {a['channel']} | {a['metric']}={a['value']:.4f} (z={a['zscore']:.2f})" for a in anomalies[:30])
            prompt = f"""You are a revenue ops assistant.
Context (KB excerpts):
{context}

Anomalies:
{bullet_anoms if bullet_anoms else '(none)'}

Write a concise, executive report: (1) Summary, (2) Most likely causes, (3) Recommended actions tied to KB, (4) Next steps.
Keep it under 200-300 words. Include a short 'Sources' section with the file names.
"""
            resp = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[{"role":"user","content":prompt}],
                temperature=0.2,
            )
            content = resp.choices[0].message.content.strip()
            return content
        except Exception:
            return _template(anomalies, sources)
    else:
        return _template(anomalies, sources)
