"""Run controlled, ephemeral Codex trials. No account data is copied."""
import argparse, csv, hashlib, json, os, subprocess, tempfile, time
from pathlib import Path
from statistics import median

def read(path):
    return path.read_text(encoding="utf-8")

def run(prompt):
    binary = os.getenv("CODEX_APP_RUNTIME_CLI_PATH") or "codex"
    args = [binary, "-a", "never", "exec", "--ignore-user-config", "-c",
            "project_doc_max_bytes=0", "--ephemeral", "--skip-git-repo-check",
            "--sandbox", "read-only", "--json", "-"]
    with tempfile.TemporaryDirectory() as folder:
        start = time.perf_counter()
        proc = subprocess.run(args, cwd=folder, input=prompt.encode(), capture_output=True, timeout=150)
        duration = round(time.perf_counter() - start, 3)
    events = [json.loads(line) for line in proc.stdout.splitlines() if line.startswith(b"{")]
    if proc.returncode or not events or events[-1]["type"] != "turn.completed":
        raise RuntimeError("Session interrompue, vérifier le client et ses autorisations avant reprise.")
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    if not items or any(x["type"] not in ("agent_message", "reasoning") for x in items):
        raise RuntimeError("Session hors protocole, campagne suspendue.")
    usage = events[-1]["usage"]
    return dict(seconds=duration, inputs=usage["input_tokens"], outputs=usage["output_tokens"],
                cached=usage.get("cached_input_tokens"), total=usage["input_tokens"]+usage["output_tokens"],
                model=events[0].get("model"), answer=[x["text"] for x in items if x["type"]=="agent_message"][-1])

def report(folder):
    rows = [json.loads(read(p)) for p in sorted(folder.glob("trial-*.json"))]
    if not rows:
        raise ValueError("Aucun essai")
    lines = ["# Mesures locales", "", "| Version | Essais | Médiane (s) | Entrées | Sorties | Total brut | Cache inclus |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for version in sorted({row["version"] for row in rows}):
        group = [r for r in rows if r["version"] == version]
        values = [version,len(group),round(median(r["seconds"] for r in group),3)]
        for field in ("inputs","outputs","total","cached"):
            values.append(sum(r[field] for r in group) if all(r[field]!=None for r in group) else "ND")
        lines.append("| "+" | ".join(map(str,values))+" |")
    lines.append("\nVérifier la couverture des cas et évaluer les réponses avec scenarios.json avant de comparer.")
    (folder/"mesures.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    with (folder/"trials.csv").open("w",encoding="utf-8-sig",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],delimiter=";")
        writer.writeheader()
        writer.writerows(rows)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("folder",type=Path)
    parser.add_argument("versions",nargs="*",type=Path)
    parser.add_argument("--rounds",type=int,default=2)
    parser.add_argument("--report",action="store_true")
    args=parser.parse_args()
    if args.report:
        return report(args.folder)
    if not args.versions or args.rounds<1:
        parser.error("Indiquer au moins une version et une répétition.")
    args.folder.mkdir(parents=True,exist_ok=False)
    cases=json.loads(read(Path(__file__).with_name("scenarios.json")))
    n=len(args.versions)
    index=0
    for repeat in range(args.rounds):
        for j,(case,task,criteria) in enumerate(cases):
            order=[(j+i+repeat//2)%n for i in range(n)]
            for k in (order[::-1] if repeat%2 else order):
                root=args.versions[k]
                body=read(root/"SKILL.md")
                if case=="audit":
                    body+="\n"+read(root/"references/routing.md")
                if case=="reprise":
                    body+="\n"+read(root/"references/integrations.md")
                prompt=("Applique le skill organisation ci-dessous, déjà chargé pour cette demande. "
                        "Travaille seul, sur les seules données fournies, sans outil, sans accès externe ni écriture. "
                        "Réponds en français.\n<skill>\n"+body+"\n</skill>\nDemande : "+task)
                row=dict(index=index,version=k+1,case=case,repeat=repeat+1,
                         sha256=hashlib.sha256(body.encode()).hexdigest(),**run(prompt))
                (args.folder/f"trial-{index:04}.json").write_text(json.dumps(row,ensure_ascii=False),encoding="utf-8")
                print(index,case,k+1,row["seconds"],row["total"],flush=True)
                index+=1
                report(args.folder)

if __name__=="__main__":
    main()
