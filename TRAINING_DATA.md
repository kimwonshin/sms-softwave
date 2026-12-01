# R5가 학습한 전체 자료

대상 `rtmw-data-r5-tcn-u97-seed42`, checkpoint `039586501e031fc5ed8dbe80fa362337087a906e6ed5d66c5fd42726ffacae33`. best epoch16까지의 실제 사용 자료를 조사했습니다.

## 읽을 수 있는 목록

- [원본 문장 정답 전체](training/all_sentence_sequences.md)
- [결합 정답 전체](training/all_compositional_sequences.md)
- [고립 단어 라벨 전체](training/all_word_labels.md)
- [전체 순서 CSV](training/sequence_catalog.csv)
- [구체적인 파일 형식](training/schema.md)

원본 문장41924건·단어4335건·결합4050건의 후보 풀50309건에서 학습했습니다. 원본의3추출기 변형을 펼치면142827레코드이며 그중139592개가16epoch 동안 실제로 선택됐습니다. 단어별 균형과 결합 순서·농인·각도 균형 샘플링으로 같은 자료가 여러 번 쓰여 총670784회 노출됐습니다.

원본 UID는 모두 한 번 이상 쓰였고, 결합4050개 중4043개 변형이 사용됐습니다. `used_draw_count=0`은 후보였지만 이 seed의 선택 checkpoint 학습에서 뽑히지 않은 자료입니다. 이7개 결합 변형을 실제 사용 자료인 것처럼 표시하지 않습니다.

## 정확한 사용 이력 복원

고정된 R5 설정, 원래 input manifest, 순수 deterministic sampler와 UID별 추출기 순환 규칙을 다시 실행했습니다. 각 epoch의 토큰 노출수·추출기 노출수·코퍼스 노출수·프레임 합계·고유 결합 그룹·정답 배열 집합·고유 sample 수가 원래 저장된 로그와 모두 일치함을 확인했습니다. `summary.json.replay_checks`와 `history.json`을 함께 제공합니다.

`epoch_draws.jsonl.gz`는 `[epoch, draw_position_before_length_bucketing, record_index]`이며 실제 길이별 optimizer 배치 순서가 아닙니다. `record_index`를 전체 레코드 파일과 연결하면 WORD/SEN ID와 결합 부모까지 확인할 수 있습니다.

## 정답 범위

vocabulary.json의97개 Gloss를 하나의 CTC에서 인식합니다. 고립 단어는 길이1의 정답 시퀀스로 같은 CTC를 학습했습니다. 문장과 응급 단어를 별도 분류기로 나눈 모델이 아닙니다. 품질 입력은 검출 점수와 마스크의 곱을 평균한 값입니다. UNKNOWN은 자동 gap 프레임 보조 감독, 질문은 유효한 원본 태그만 사용하며 합성 자료는 미확정일 수 있습니다.

오른쪽은 실제 학습 목록에서 word 코퍼스에만 있습니다. 이 때문에100문장에 임의의 새 오른쪽 순서를 만들어 추가하지 않았습니다. 신체 다리는 유효 학습 자료가 없어 출력97개에서 제외했습니다.

## 자료를 세는 단위

같은 원본의5각도와3추출기 변형은 다른 촬영자나 독립 문장으로 세지 않습니다. Train은 REAL01~16 중06·08 제외14명이며 REAL17은 기존 Test, REAL06은 calibration, REAL08은 selection입니다. 이 저장소의 전체 학습 목록은 Train만 포함합니다. 모든 결합 부모의 농인·각도가 자식과 같고 heldout농인이 섞이지 않는지 확인했습니다.

선정100개는94개의 실제 결합 키포인트와6개의 병원 이동 원본 문장입니다.97라벨 실사 참고 영상은REAL01/F에서만 골랐으며, 전체 학습 농인14명·5각도 원본 영상 전체가 이97개 영상으로 대체된다는 뜻이 아닙니다. 전체 자료의 정체성과 사용 이력은 목록에 남아 있습니다.
