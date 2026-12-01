# 저장된 모델 입력으로 확인하기

이 저장소를 열람할 때는 모델 설치가 필요하지 않습니다. 실제 R5 코드 환경에서 동봉 NPZ를 추론하려면 저장된 `input_source`에 맞는 프로필을 선택합니다.14개 예시는 DWPose 결합 자료에서 골랐으므로 모든 NPZ를 RTMW 프로필로 보정하지 않습니다.

```bash
# sms_server의 CV 코드 환경에서 실행. 경로는 자신의 checkout에 맞춤.
export PYTHONPATH="$PWD/ai/src:$PWD/ai"
python -m sign_recognition.inference \
  --checkpoint /path/to/rtmw-data-r5-tcn-u97-seed42/best.pt \
  --profile /path/to/sms-softwave/profiles/rtmw.json \
  --input-source rtmw \
  --landmarks /path/to/sms-softwave/model_inputs/D001.npz --device cpu
```

각 문장의 실제 source는 sentences.json, model_inputs NPZ의 `input_source`에 있습니다. source가dwpose이면 `profiles/dwpose.json`과 `--input-source dwpose`를 사용합니다. 두 프로필은 같은 R5 체크포인트에 연결된 각 추출기의 보정입니다.

결합 미리보기 MP4는 키포인트를 그린 영상이므로 실사 영상처럼 RTMW로 다시 추출해 비교하지 않습니다. NPZ를 직접 모델에 넣거나 사람 참고 영상을 보고 실제로 수어를 촬영합니다. 모델 입력에는 정답 Gloss도 참고로 들어 있지만 추론 코드는 특징과quality만 사용합니다. 정답을 모델에 넣어 예측하게 하는 방식이 아닙니다.
