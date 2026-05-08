"""
Phase 4: DummyDataGenerator PoC — 더미 데이터 생성 테스트
TRD §20.3: 모든 OrderStatus 상태 포함, Sample 5개+
"""
import sys
import os
import json
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from generate_dummy_data import generate_data


ALL_ORDER_STATUSES = {"RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE"}


class TestGeneratorOutput:
    """더미 데이터 생성 기본 검증."""

    def test_generates_correct_number_of_samples(self):
        """--samples N 옵션 시 N개 Sample이 생성된다."""
        data = generate_data(num_samples=5, num_orders=10)
        assert len(data["samples"]) == 5

    def test_generates_correct_number_of_orders(self):
        """--orders N 옵션 시 N개 Order가 생성된다."""
        data = generate_data(num_samples=5, num_orders=20)
        assert len(data["orders"]) == 20

    def test_generated_data_has_all_status_types(self):
        """생성 데이터에 모든 OrderStatus가 포함된다. TRD §20.3"""
        data = generate_data(num_samples=5, num_orders=20)
        statuses = {order["status"] for order in data["orders"]}
        assert ALL_ORDER_STATUSES == statuses, f"누락된 상태: {ALL_ORDER_STATUSES - statuses}"

    def test_generated_json_is_valid_schema(self):
        """생성 데이터가 필수 키를 포함한 유효한 스키마다."""
        data = generate_data(num_samples=5, num_orders=10)
        assert "samples" in data
        assert "orders" in data
        assert "production_jobs" in data
        assert "production_queue" in data
        assert "production_line" in data

        for s in data["samples"]:
            assert "sample_id" in s
            assert "name" in s
            assert "stock_quantity" in s
            assert "yield_rate" in s
            assert "average_production_time" in s

        for o in data["orders"]:
            assert "order_id" in o
            assert "sample_id" in o
            assert "status" in o
            assert "quantity" in o

    def test_production_jobs_match_producing_orders(self):
        """PRODUCING 상태 주문에는 ProductionJob이 매칭된다."""
        data = generate_data(num_samples=5, num_orders=20)
        producing_orders = [o for o in data["orders"] if o["status"] == "PRODUCING"]
        job_order_ids = {j["order_id"] for j in data["production_jobs"]}

        for order in producing_orders:
            assert order["order_id"] in job_order_ids, \
                f"PRODUCING 주문 {order['order_id']}에 ProductionJob이 없다"
