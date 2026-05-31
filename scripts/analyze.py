from pathlib import Path
import csv


DATA_PATH = Path("data/sample.csv")
RESULTS_DIR = Path("results")
SUMMARY_PATH = RESULTS_DIR / "summary.txt"


def read_values(path):
    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return [float(row["value"]) for row in reader]


def build_summary(values):
    average = sum(values) / len(values)
    lines = [
        "分析結果の要約",
        "",
        f"件数: {len(values)}",
        f"平均値: {average:.2f}",
        f"最小値: {min(values):.2f}",
        f"最大値: {max(values):.2f}",
    ]
    return "\n".join(lines) + "\n"


def main():
    values = read_values(DATA_PATH)
    RESULTS_DIR.mkdir(exist_ok=True)
    SUMMARY_PATH.write_text(build_summary(values), encoding="utf-8")
    print(f"{SUMMARY_PATH} を作成しました。")


if __name__ == "__main__":
    main()
