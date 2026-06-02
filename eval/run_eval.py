import json
import subprocess
from pathlib import Path

QUESTIONS_FILE = "eval/questions.jsonl"

CONFIGS = {
    "baseline": "src/baseline.py",
    "no_planner": "src/no_planner.py",
    "no_reflector": "src/no_reflector.py",
    "full_agent": "src/rag_pipeline.py"
}


def load_questions():

    questions = []

    with open(
        QUESTIONS_FILE,
        "r"
    ) as f:

        for line in f:

            questions.append(
                json.loads(line)
            )

    return questions


def run_config(
    script_path,
    question
):

    process = subprocess.Popen(
        ["python", script_path],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    stdout, stderr = process.communicate(
        question + "\nexit\n"
    )

    return stdout


def main():

    questions = load_questions()

    Path(
        "eval/predictions"
    ).mkdir(
        exist_ok=True
    )

    for config_name, script_path in CONFIGS.items():

        output_file = (
            f"eval/predictions/{config_name}.jsonl"
        )

        print(
            f"\nRunning {config_name}"
        )

        with open(
            output_file,
            "w"
        ) as f:

            for q in questions:

                answer = run_config(
                    script_path,
                    q["question"]
                )

                result = {
                    "id": q["id"],
                    "question": q["question"],
                    "answer": answer
                }

                f.write(
                    json.dumps(result)
                    + "\n"
                )

        print(
            f"Saved -> {output_file}"
        )


if __name__ == "__main__":
    main()