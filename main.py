import os
import time
from pathlib import Path
from openai import OpenAI  # pyright: ignore
from pypdf import PdfReader  # pyright: ignore

BASE_URL = os.getenv("FERMION_BASE_URL", "http://127.0.0.1:8000/v1")
MODEL_NAME = os.getenv("FERMION_MODEL", "neutrino-2")
INPUT_DIR = Path("inputs")
OUTPUT_DIR = Path("outputs")


def read_input_document(path: Path) -> str:
    """Read text from PDF, CSV, or Markdown input files."""
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return path.read_text(encoding="utf-8")


def verify_runtime(client: OpenAI) -> None:
    """Verify local Fermion server is reachable before running tasks."""
    try:
        client.models.list()
    except Exception as exc:
        raise RuntimeError(
            f"Fermion server unreachable at {BASE_URL}. Start it with: fermion serve neutrino-2 --kv auto"
        ) from exc


def run_task(client: OpenAI, slug: str, prompt: str, input_path: Path, effort: str) -> dict:
    """Query Neutrino-2 on the input document and write a Markdown report."""
    doc_text = read_input_document(input_path)
    t0 = time.perf_counter()
    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a concise business analyst. Cite exact figures and IDs from the source document."},
            {"role": "user", "content": f"{prompt}\n\nSource Document ({input_path.name}):\n{doc_text}"},
        ],
        extra_body={"reasoning_effort": effort},
        max_tokens=2048,
    )
    elapsed = round(time.perf_counter() - t0, 2)
    content = resp.choices[0].message.content or ""
    tokens = getattr(resp.usage, "completion_tokens", max(1, len(content.split())))
    speed = round(tokens / max(elapsed, 0.01), 1)

    md_out = OUTPUT_DIR / f"{slug}.md"
    md_out.write_text(content, encoding="utf-8")

    return {"task": slug, "deliverable": f"outputs/{slug}.md", "tokens": tokens, "elapsed": elapsed, "speed": speed}


def task_1_complaint_intelligence(client: OpenAI) -> dict:
    return run_task(
        client,
        "1_complaint_intelligence",
        "Find the most serious recurring customer problems, identify which ones are growing, and recommend the five actions a financial company should take first.",
        INPUT_DIR / "1_complaint_intelligence.pdf",
        effort="medium",
    )


def task_2_ecommerce_leakage(client: OpenAI) -> dict:
    return run_task(
        client,
        "2_ecommerce_leakage_report",
        "Find the seller, product and delivery patterns most associated with unhappy customers. Show where the business should intervene first.",
        INPUT_DIR / "2_ecommerce_leakage_orders.csv",
        effort="high",
    )


def task_3_market_entry(client: OpenAI) -> dict:
    return run_task(
        client,
        "3_market_entry_shortlist",
        "Compare these markets for a small technology business considering expansion. Rank the countries, explain the trade-offs and identify which missing information could change the decision.",
        INPUT_DIR / "3_market_entry_brief.md",
        effort="medium",
    )


def update_benchmark_report(rows: list[dict]) -> None:
    lines = [
        "# Neutrino-2 Generation Benchmark Report",
        "",
        "| Task | Deliverable | Tokens Generated | Time (sec) | Speed (tok/s) | Model Memory Footprint |",
        "|---|---|---:|---:|---:|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['task']} | {r['deliverable']} | {r['tokens']} | {r['elapsed']} | {r['speed']} | 4.80 GB Weights + Fermion-KV |"
        )
    (OUTPUT_DIR / "generation_benchmark_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


TASKS = [task_1_complaint_intelligence, task_2_ecommerce_leakage, task_3_market_entry]


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    client = OpenAI(base_url=BASE_URL, api_key="local")
    verify_runtime(client)
    results = [fn(client) for fn in TASKS]
    update_benchmark_report(results)
    print(f"Completed {len(results)} Neutrino-2 tasks. Report saved to outputs/generation_benchmark_report.md")


if __name__ == "__main__":
    main()
