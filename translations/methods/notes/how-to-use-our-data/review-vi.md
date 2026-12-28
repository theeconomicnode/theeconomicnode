# Translation review: /vi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c8a2837ba6a2ed7e6497147a8dbda69d482ba737bd62d55c70f44e57c57d541a`; 16584 tokens in, 4885 out; about $0.08.

## Verdict

Only after the fixes below. The translation narrows some instructions to code or downloading, leaves a spreadsheet calculation open to misreading, and does not adequately explain several terms that readers need to interpret the data.

## Findings

- **F1** (major, segment 2): The standalone description adds «mã» to «bằng vài dòng mã». The English says «in a few lines» without specifying code, and the guide also shows how to reproduce a published number without code.  
  Proposed fix: Tự xem các con số đằng sau một nghiên cứu về Bitcoin: tải dữ liệu, tái lập một phát hiện đã công bố trong vài dòng và thử tìm lời giải cho những câu hỏi của riêng bạn.
- **F2** (major, segment 6): «Cộng ba cột» can be read as adding the three columns together. The worked example requires a separate total for each column.  
  Proposed fix: Trong bảng tính, hãy lọc lấy các hàng thuộc năm 2025 và nhóm số tiền nhỏ, tính tổng riêng cho từng cột trong ba cột, rồi làm một phép tính đơn giản. Kết quả là 3,9%, đúng con số mà nghiên cứu báo cáo.
- **F3** (major, segment 9): «Cách tải dữ liệu» reads as instructions for downloading the file, whereas «how to load it» means bringing the data into the tool being used. The guide includes tools that read the file directly from the site.  
  Proposed fix: Replace «cách tải dữ liệu» with «cách nạp dữ liệu vào công cụ đang dùng».
- **F4** (critical, segment 13): The first-use gloss «đồng tiền riêng lẻ» can mean an individual currency or a whole coin. The 3.9% is a share of the count of separate pieces of bitcoin, not a share of currencies, whole bitcoins, or the amount of bitcoin.  
  Proposed fix: Replace «tỷ lệ các coin (đồng tiền riêng lẻ) này» with «tỷ lệ trong số các coin này (mỗi coin là một phần bitcoin riêng biệt, có thể lớn hoặc nhỏ)».
- **F5** (major, segment 25): «Sats» is not defined at its first use, leaving readers without the unit they need to interpret the two rounding thresholds.  
  Proposed fix: Insert «Một sat là một phần trăm triệu của một bitcoin.» before the sentence beginning «Bội số của 10.000 sats».
- **F6** (major, segment 41): «Các giao dịch gộp» can suggest transactions that consolidate outputs, which is a separate category in the table. Here the comparison is specifically for the <code>batch</code> category.  
  Proposed fix: Replace «để xem các giao dịch gộp khác ra sao» with «để xem các giao dịch theo lô khác ra sao».
- **F7** (major, segment 44): «Lightning» is left unexplained at its first use, so a reader unfamiliar with it cannot tell which payments this limitation excludes.  
  Proposed fix: Replace «qua Lightning» with «qua Lightning (mạng thanh toán Bitcoin không ghi từng khoản thanh toán vào sổ cái công khai)».

## Could not verify

- Segment 44: The Vietnamese version of the linked study was not supplied, so I could not verify that «Những gì nghiên cứu không cho thấy» exactly matches its published section heading.
