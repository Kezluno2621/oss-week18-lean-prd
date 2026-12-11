"""E1 가상 사례 생성. 실제 사용자 데이터가 포함되지 않는다."""
import csv
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

KST = timezone(timedelta(hours=9))
BASE = datetime(2026, 12, 14, 9, tzinfo=KST)
OUTPUT = Path(__file__).with_name("simulated-participants.csv")

# 추천 번호/이유는 고정 입력 목록을 대상으로 운영자가 적용한 값이다.
# 착수 지연과 피드백은 판정 분기 재현용 가정으로 고정한다.
CASES = [
    ([("통계 문제 풀이", 0, 135), ("영어 요약", 0, 45)], 1,
     "같은 날 마감인 두 과제 중 통계 문제 풀이에 더 긴 작업 시간이 필요하다.",
     30, "빠른 착수", "가상 반응 · 시간이 오래 걸린다는 이유를 보고 바로 문제 풀이를 시작했다."),
    ([("운영체제 보고서", 1, 220), ("경제학 연습문제", 2, 75), ("영어 독해", 2, 50)], 1,
     "운영체제 보고서가 먼저 마감되고 예상 소요 시간도 길어 남는 시간이 가장 적다.",
     480, "일정 제약 후 착수", "가상 반응 · 수업이 끝난 뒤에야 보고서 초안을 시작했다."),
    ([("팀 발표 초안", 1, 1600), ("객관식 퀴즈", 0, 160)], 2,
     "두 과제의 착수 여유가 같아 마감이 더 이른 객관식 퀴즈를 먼저 고른다.",
     1440, "경계 시각 착수", "가상 반응 · 다음 날 같은 시각에 퀴즈의 첫 문항을 풀기 시작했다."),
    ([("데이터 실습", 1, 180), ("회계 연습문제", 1, 180)], 1,
     "마감과 소요 시간이 같아 입력 순서가 앞선 데이터 실습을 먼저 고른다.",
     1560, "의존성으로 지연", "가상 반응 · 실습 파일 접근이 늦어 24시간이 지난 뒤 시작했다."),
    ([("문학 감상문", 1, 100), ("수학 문제 세트", 2, 170)], 1,
     "문학 감상문의 마감이 더 가까워 예상 작업 시간을 빼면 착수 여유가 가장 작다.",
     None, "미응답", "가상 상태 · 착수 추적에 미응답. 참여자 발화는 생성하지 않았다."),
]


def main():
    rows = []
    for i, (tasks, picked, reason, delay, category, feedback) in enumerate(CASES, 1):
        viewed = BASE + timedelta(minutes=15 * (i - 1))
        entries = [
            dict(code=f"T{j}", title=title, due=(BASE.date() + timedelta(days=day)).isoformat(), minutes=minutes)
            for j, (title, day, minutes) in enumerate(tasks, 1)
        ]
        rows.append({
            "data_origin": "가상 데이터 · 실제 참여자 없음",
            "participant_id": f"SIM-{i:02}",
            "task_list": json.dumps(entries, ensure_ascii=False),
            "recommended_code": f"T{picked}",
            "recommended_task": entries[picked - 1]["title"],
            "recommendation_reason": reason,
            "confirmed_at_kst": viewed.isoformat(timespec="minutes"),
            "started_at_kst": (viewed + timedelta(minutes=delay)).isoformat(timespec="minutes") if delay is not None else "",
            "started_within_24h": "yes" if delay is not None and delay <= 1440 else "no",
            "feedback_category": category,
            "qualitative_feedback": feedback,
        })
    with OUTPUT.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"가상 데이터 {len(rows)}건 생성: {OUTPUT.name}")


if __name__ == "__main__":
    main()
