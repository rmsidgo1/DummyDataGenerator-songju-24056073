# DummyDataGenerator-songju-24056073

> **PoC Phase 4 — 테스트용 더미 데이터 생성 CLI 검증**

---

## 개발 이력 (Development Trace)

이 레포지토리는 통합 Phase 기반 개발 레포지토리에서 분리된 PoC 제출물입니다.  
실제 TDD 개발 과정(실패 테스트 커밋 → 구현 커밋)은 아래 링크에서 확인할 수 있습니다.

| 항목 | 내용 |
|---|---|
| **통합 레포** | [SampleOrderSystem-songju-24056073](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073) |
| **PLAN Phase** | [Phase 4 — DummyDataGenerator PoC](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/blob/master/PLAN.md#phase-4-dummydatagenerator-poc) |
| **설계 문서** | [docs/design/phase-4-dummy-data-generator.md](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/blob/master/docs/design/phase-4-dummy-data-generator.md) |

### 관련 커밋

| 커밋 | 메시지 |
|---|---|
| [`a53ba29`](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/commit/a53ba29) | `test: add failing generator tests for DummyDataGenerator PoC` |
| [`15c6ef0`](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/commit/15c6ef0) | `feat: implement dummy data generator CLI script` |
| [`0ebea87`](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/commit/0ebea87) | `docs: mark phase 4 complete` |

> 테스트 실패 상태 커밋(`test:`) → 구현 커밋(`feat:`) 순서로 TDD 절차가 기록되어 있습니다.

---

## 목적

테스트용 더미 데이터 생성 CLI 검증 PoC.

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
