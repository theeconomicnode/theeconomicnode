# Translation review: /ko/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `6b2562f1d1f93e44ad42fd039b9a6019ebb58a7291221c40cb75e11f36bf3940`; 6292 tokens in, 2634 out; about $0.02.

## Verdict

Only after the fixes below. The translation mislabels the location of the study materials and adds a description of how the calm-day check selects days that the English does not state.

## Findings

- **F1** (major, segment 15): “3부” means “Part 3,” but the English directs readers to “layer 3.” This changes the label readers need to locate the materials.  
  Proposed fix: 각 연구의 자료는 해당 연구 페이지의 레이어 3에 공개됩니다.
- **F2** (major, segment 24): “가격 변동이 작은 날을 대상으로 한” adds a description of which days the check covers. The English names the “calm-day check” and specifies its required input, but does not state a day-selection criterion.  
  Proposed fix: Replace “가격 변동이 작은 날을 대상으로 한 평온한 날 점검” with “ ‘평온한 날’ 점검” (without the leading space).

## Could not verify

- The script and sample output introduced in segments 17–18 were not included in the supplied segments, so their preservation could not be checked.
