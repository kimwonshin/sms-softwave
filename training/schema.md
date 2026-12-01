# 학습 목록 스키마

- `eligible_records.jsonl.gz`: 추출기 변형까지 펼친 전체 후보142827개. `used_draw_count > 0`인139592개가16epoch 동안 실제 사용된 자료다. `record_index`는1부터 시작하는 이 파일의 고정 행 번호다.
- `used_record_indices.csv.gz`: 실제 사용한 행 번호·횟수·epoch. 전체 속성은 위 레코드 파일과 연결한다.
- `epoch_draws.jsonl.gz`: 각 행 `[epoch, draw_position_before_length_bucketing, record_index]`. 총670784회 샘플 노출이며 길이별 배치 정렬 전 draw 순서다. optimizer minibatch 순서라고 주장하지 않는다.
- `sequence_catalog.json/csv`: 원본 문장·단어·결합에서 실제 등장한 전체1465개 Gloss 정답 순서. 동일 배열이 여러 코퍼스에 나타날 수 있다.
- `compositional_parent_sources.jsonl.gz`: 결합에 쓰인 모든 부모 원본의 ID·A/C·원천/라벨 해시·사용한 자식 레코드. 부모에서 잘라 쓴 구간은 해당 자식 레코드의 `parents.frame_start/frame_end`로 확인한다.
- `cache_manifest.json`: 원래 모델 입력 features.npy·aux.npy의 shape/dtype과 학습 때 고정된 SHA256. `cache_id`와 레코드의 `cache_start/cache_end_exclusive`를 함께 사용한다.
- `history.json`: 실제 저장된16epoch 학습 로그. `summary.json.replay_checks`는 이번 재현과 로그의 일치 확인이다.
- `demo_self_checks.json`: 선정100개 학습 예시의 R5 예측 대조. 이 예측을 선정에 썼으므로 독립 Test 정확도가 아니다.

레코드의 `corpus`는 sentence / word / compositional, `source`는 mediapipe / dwpose / rtmw다. 단어 ID와 농인·각도는 원래 `sample_id`에 남아 있다. `used_epochs`는 이 자료가 한 번 이상 뽑힌 epoch, `used_draw_count`는 반복을 포함한 총 횟수다. 후보인데 사용되지 않은 자료는0회로 표시한다.

결합 레코드는 부모 원본·잘라 쓴 프레임·Gloss 구간·보간 bridge·생성 프레임 수를 기록한다. 자연스러운 새 수어 문장 촬영과 같다고 보지 않는다. 부모와 자식의 농인·각도가 같은지 확인했고 Train에서 REAL06/08/17/18을 제외했다.

이 폴더는 전체 학습 자료의 목록·정답·출처·사용 이력이다. 선정100건의 실제 키포인트는 `/keypoints`, 모델 입력과 quality는 `/model_inputs`에 함께 제공한다. 모델 입력 전체 캐시의 실체 위치는 원래 학습 서버에서 cache_id에 대응시키며, 이 저장소에는 그 인덱스와 고정 해시가 들어 있다.
