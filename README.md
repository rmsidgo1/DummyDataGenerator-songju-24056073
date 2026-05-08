# DummyDataGenerator-songju-24056073

## 목적

테스트용 더미 데이터 생성 CLI 검증 PoC (Phase 4).

- Sample 5개 이상 생성
- 모든 OrderStatus 상태별 주문 생성 (RESERVED, REJECTED, PRODUCING, CONFIRMED, RELEASE)
- ProductionJob 생성 (PRODUCING 주문에 매칭)

## 파일 구성

```
DummyDataGenerator-songju-24056073/
├── generate_dummy_data.py      # 더미 데이터 생성 CLI 스크립트
└── tests/
    └── test_generator.py       # 생성 데이터 검증 테스트 (5개)
```

## 실행 방법

```bash
python generate_dummy_data.py --output data/app_data.json --samples 5 --orders 20
# 생성 완료: data/app_data.json (Sample 5개, Order 20개)
```

## 테스트 방법

```bash
pytest tests/ -v
# 결과: 5 passed
# - 정확한 수량 생성 확인
# - 모든 OrderStatus 상태 포함 확인
# - JSON 스키마 유효성 확인
# - PRODUCING 주문에 ProductionJob 매칭 확인
```

---

## Development Trace

This PoC was separated from the integrated phase-based development repository.

The related development history can be verified in:

- **Repository**: `SampleOrderSystem-songju-24056073`
- **PLAN phase**: Phase 4 — DummyDataGenerator PoC
- **Design document**: `docs/design/phase-4-dummy-data-generator.md`
- **Related commits** (in `SampleOrderSystem-songju-24056073`):
  - `a53ba29` `test: add failing generator tests for DummyDataGenerator PoC`
  - `15c6ef0` `feat: implement dummy data generator CLI script`
  - `0ebea87` `docs: mark phase 4 complete`

The TDD process (failing tests committed first → implementation → passing tests) is recorded in the commit history of the integrated repository above.

This separated PoC repository is submitted as an independent deliverable, while the detailed phase-based TDD development trace is preserved in the final integrated repository (`SampleOrderSystem-songju-24056073`).
