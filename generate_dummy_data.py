"""
더미 데이터 생성 스크립트.
TRD §20.3: Sample 5개+, 모든 OrderStatus 상태, ProductionJob 포함.
"""
import json
import argparse
import random
from datetime import datetime, timedelta

ALL_STATUSES = ["RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE"]


def generate_data(num_samples: int = 5, num_orders: int = 20) -> dict:
    """더미 데이터를 생성하여 dict로 반환."""
    now = datetime.now()

    # Sample 생성
    samples = []
    for i in range(1, num_samples + 1):
        samples.append({
            "sample_id": f"S-{i:03d}",
            "name": f"반도체 시료-{chr(64 + i)}",
            "average_production_time": round(random.uniform(0.5, 2.0), 2),
            "yield_rate": round(random.uniform(0.75, 0.98), 2),
            "stock_quantity": random.randint(0, 200),
            "created_at": (now - timedelta(days=random.randint(1, 30))).isoformat(),
            "updated_at": now.isoformat(),
        })

    # Order 생성 — 모든 상태 최소 1개 보장
    orders = []
    production_jobs = []
    production_queue = []

    status_pool = ALL_STATUSES.copy()
    # 각 상태 최소 1개씩 할당 후 나머지 랜덤
    assigned_statuses = status_pool + [
        random.choice(ALL_STATUSES) for _ in range(max(0, num_orders - len(ALL_STATUSES)))
    ]
    random.shuffle(assigned_statuses)
    assigned_statuses = assigned_statuses[:num_orders]

    for i, status in enumerate(assigned_statuses, 1):
        sample = random.choice(samples)
        qty = random.randint(5, 100)
        order = {
            "order_id": f"ORD-{i:04d}",
            "sample_id": sample["sample_id"],
            "customer_name": f"고객_{i:03d}",
            "quantity": qty,
            "status": status,
            "created_at": (now - timedelta(hours=random.randint(1, 48))).isoformat(),
        }

        if status in ("CONFIRMED", "PRODUCING", "RELEASE"):
            order["approved_at"] = (now - timedelta(hours=random.randint(1, 24))).isoformat()
        if status == "REJECTED":
            order["rejected_at"] = (now - timedelta(hours=random.randint(1, 24))).isoformat()
        if status == "RELEASE":
            order["released_at"] = (now - timedelta(minutes=random.randint(30, 120))).isoformat()

        orders.append(order)

        # PRODUCING 주문에 ProductionJob 생성
        if status == "PRODUCING":
            stock = sample["stock_quantity"]
            shortage = max(1, qty - stock)
            actual_qty = max(1, int(shortage / (sample["yield_rate"] * 0.9)) + 1)
            total_time = round(sample["average_production_time"] * actual_qty, 2)
            job_id = f"JOB-{i:04d}"
            job = {
                "job_id": job_id,
                "order_id": order["order_id"],
                "sample_id": sample["sample_id"],
                "shortage_quantity": shortage,
                "actual_production_quantity": actual_qty,
                "total_production_time": total_time,
                "status": "WAITING",
                "enqueued_at": order["approved_at"],
                "started_at": None,
                "completed_at": None,
            }
            production_jobs.append(job)
            production_queue.append(job_id)

    return {
        "samples": samples,
        "orders": orders,
        "production_jobs": production_jobs,
        "production_queue": production_queue,
        "production_line": {"current_job_id": None, "is_running": False},
        "metadata": {"schema_version": 1, "updated_at": now.isoformat()},
    }


def main():
    parser = argparse.ArgumentParser(description="더미 데이터 생성")
    parser.add_argument("--output", default="data/app_data.json")
    parser.add_argument("--samples", type=int, default=5)
    parser.add_argument("--orders", type=int, default=20)
    args = parser.parse_args()

    data = generate_data(num_samples=args.samples, num_orders=args.orders)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"생성 완료: {args.output} (Sample {args.samples}개, Order {args.orders}개)")


if __name__ == "__main__":
    main()
