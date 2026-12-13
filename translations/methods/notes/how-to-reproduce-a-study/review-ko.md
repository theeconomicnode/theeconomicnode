# Translation review: /ko/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `93b02defab62cefaed8ea967d0e31c657520a1c6810eb7053f5ca50a5a61ed75`; 6262 tokens in, 3926 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish independent replication from reproduction, identify where the study materials are published, and clarify what the file comparison checks and what data are needed to rerun the calm-day check.

## Findings

- **F1** (major, segment 12): “재연” means reenactment, not independent replication with newly built data and separately written code. “그 결과” also leaves unclear that the challenge page explains how to submit an independent replication.  
  Proposed fix: <b>독립 재현:</b> 다른 연구자가 자신의 코드로 블록체인에서 데이터를 다시 구축해 같은 답을 얻는 것입니다. 가장 강력한 확인 방법이며, 외부 연구자만 수행할 수 있습니다. 독립 재현 결과를 우리에게 보내는 방법은 <a href="/challenge/">이의 제기 페이지</a>에 나와 있습니다.
- **F2** (major, segment 15): “제3부” identifies Part 3 of a document, whereas “layer 3” identifies a layer of the study page where readers can find the materials.  
  Proposed fix: 각 연구의 자료는 해당 연구 페이지의 제3계층에 공개됩니다.
- **F3** (major, segment 19): “검정 결과, 모든 표, 모든 차트가 각 SVG의 마지막 바이트까지 일치한다” attaches the SVG detail to all three categories, as if the test results and tables were also SVGs. The byte-for-byte match covers all twelve files, including each SVG.  
  Proposed fix: 열두 개 파일이 바이트 하나하나까지 일치한다는 것은 검정 결과와 모든 표 및 차트가 일치하고, 각 SVG 파일도 마지막 바이트까지 같다는 뜻입니다.
- **F4** (major, segment 24): “일별 고가·저가 가격 계열” and “그 계열” do not clearly identify the required data as a time series of daily highs and lows. “우리가 재배포할 수 있는 것이 아닙니다” also leaves open whether the obstacle is technical, rather than a lack of permission to redistribute the data.  
  Proposed fix: 연구 #1의 점검 중 하나는 공개된 파일만으로는 다시 실행할 수 없습니다. 가격 변동이 작은 날을 대상으로 한 점검에는 일별 고가와 저가의 시계열이 필요하지만, 우리에게는 이 자료를 재배포할 권한이 없습니다. 이 점검의 동결된 출력 결과는 변경 없이 공개되어 있고(<code>data/calm_day_results.json</code>), 코드도 공개되어 있으며(<code>code/study01_a2.py</code>), 점검에 사용한 가격 파일의 지문도 기록되어 있으므로, 해당 시계열을 가지고 있는 사람이라면 누구나 이 점검을 다시 실행할 수 있습니다.
- **F5** (major, segment 26): “네트워크가 없는 새 폴더” can be read as a local rather than a network folder. The English says the check itself runs without network access.  
  Proposed fix: 이 확인은 네트워크 연결 없이 새 폴더에서 실행되며,
- **F6** (major, segment 26): “남거나” can mean files left over from a previous run. The check fails on any extra file in the rebuilt folder, regardless of how it got there.  
  Proposed fix: 출력 폴더 전체를 양방향으로 비교하며, 누락되거나 추가되거나 내용이 달라진 파일이 하나라도 있으면 이 확인은 실패합니다.
- **F7** (major, segment 30): “재연” means reenactment and fails to carry through the distinction in segment 12: checking the data extraction requires independent replication, not merely rerunning or reenacting the original work.  
  Proposed fix: 그러려면 독립 재현과 논증이 필요하며, 둘 다 환영합니다.

## Could not verify

- The script and sample console output introduced in segments 17–18 were not supplied, so their text could not be reviewed.
