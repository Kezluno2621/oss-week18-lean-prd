"""가상 E1 CSV에서 추천 규칙과 M1을 재현한다."""
import csv
import json
from collections import Counter
from datetime import datetime, time, timedelta
from pathlib import Path

WINDOW = timedelta(hours=24)


def classify(started, sample):
    if sample != 5:
        return "판정 보류 (유효 표본 5건 필요)"
    if started >= 3:
        return "통과"
    if started <= 1:
        return "실패"
    return "재실험 검토"


def main():
    path = Path(__file__).with_name("simulated-participants.csv")
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    seen = set()
    results = Counter()
    themes = Counter()
    excluded = 0
    print("TaskFirst H1 / E1 · 가상 데이터 집계 (실제 사용자 없음)")
    for row in rows:
        participant = row["participant_id"]
        if not row["data_origin"].startswith("가상 데이터") or not participant.startswith("SIM-"):
            raise ValueError(f"가상 출처 확인 실패: {participant}")
        if participant in seen or not row["confirmed_at_kst"]:
            excluded += 1
            print(f"{participant}: 제외 (중복 ID 또는 확인 시각 없음)")
            continue
        seen.add(participant)
        confirmed = datetime.fromisoformat(row["confirmed_at_kst"])
        tasks = json.loads(row["task_list"])
        if len(tasks) < 2 or any(not task["title"].strip() or task["minutes"] <= 0 for task in tasks):
            raise ValueError(f"유효하지 않은 과제 목록: {participant}")

        def ranking(item):
            index, task = item
            deadline = datetime.combine(datetime.fromisoformat(task["due"]).date(), time(23, 59), confirmed.tzinfo)
            return deadline - confirmed - timedelta(minutes=task["minutes"]), deadline, index

        _, expected = min(enumerate(tasks), key=ranking)
        if (row["recommended_code"], row["recommended_task"]) != (expected["code"], expected["title"]):
            raise ValueError(f"수동 추천 재현 실패: {participant}")
        started = datetime.fromisoformat(row["started_at_kst"]) if row["started_at_kst"] else None
        elapsed = started - confirmed if started is not None else None
        if elapsed is not None and elapsed < timedelta(0):
            raise ValueError(f"추천 확인 전 착수: {participant}")
        within = elapsed is not None and elapsed <= WINDOW
        if row["started_within_24h"] != ("yes" if within else "no"):
            raise ValueError(f"착수 분류 불일치: {participant}")
        status = "24시간 내 착수" if within else "24시간 이후 착수" if elapsed is not None else "미응답"
        results[status] += 1
        themes[row["feedback_category"]] += 1
        duration = f" · {elapsed // timedelta(minutes=1)}분" if elapsed is not None else ""
        print(f"{participant}: 추천 일치 ({expected['title']}) · {status}{duration}")

    sample = sum(results.values())
    count = results["24시간 내 착수"]
    rate = f"{count / sample:.1%}" if sample else "계산 불가"
    print(f"추천 재현 {sample}/{len(rows)} · 제외 {excluded}건")
    print(f"M1 = {count}/{sample} = {rate}")
    print(f"24시간 이후 착수 {results['24시간 이후 착수']}건 · 미응답 {results['미응답']}건")
    print("가상 피드백 분류: " + " / ".join(f"{label} {n}건" for label, n in themes.items()))
    print(f"시나리오 판정: {classify(count, sample)}")
    for started, sample_size, expected in [(3, 5, "통과"), (5, 5, "통과"), (2, 5, "재실험 검토"),
                                          (1, 5, "실패"), (0, 5, "실패"), (3, 4, "판정 보류 (유효 표본 5건 필요)")]:
        if classify(started, sample_size) != expected:
            raise AssertionError(f"사전 판정 경계 불일치: {started}/{sample_size}")
    print("사전 판정 경계 6건 통과")


if __name__ == "__main__":
    main()
