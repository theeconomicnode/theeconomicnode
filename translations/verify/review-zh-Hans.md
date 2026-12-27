# Translation review: /zh/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9724ea5e2d7cdedde2928583938819f91cdafc0f3a948b0d9d442895b8c0c9a8`; 12592 tokens in, 3117 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish the public verification key from the private signing key, state which webpage the signature does not cover, and clarify what readers should download and when they should report a failed check.

## Findings

- **F1** (major, segment 2): “公开签名密钥” can mean a signing key that has been made public, rather than the public key used to verify signatures. The standalone description should make that distinction clear.  
  Proposed fix: 如何使用我们的公钥验证签名，核实某项研究的数据、代码或方案文件确实来自 The Economic Node 且未被改动。
- **F2** (major, segment 7): “不是它周围的网页” can be read as excluding nearby webpages without clearly excluding the page on which the files are presented.  
  Proposed fix: 签名涵盖的是文件，不包括展示这些文件的网页。
- **F3** (major, segment 9): “下面的核实所读取的密钥格式” describes the download as a format rather than a file containing the key in that format. “单独的密钥” can suggest a different key; the two downloads provide the same public key in different forms.  
  Proposed fix: 下载 <a href="/allowed_signers" download>allowed_signers</a>（其中的公钥采用下方验证命令可读取的格式），或仅包含公钥的文件 <a href="/signing-key.pub" download>signing-key.pub</a>。该公钥的指纹如下：
- **F4** (major, segment 13): “核实一项研究” can be read as fact-checking the study or validating its findings. This section checks the study's files, not its research conclusions.  
  Proposed fix: 核实研究文件
- **F5** (major, segment 14): “与 allowed_signers 一起下载” implies that readers should download allowed_signers from the study's materials page along with the other files. The English only says to put those downloads in the same folder as allowed_signers.  
  Proposed fix: 从该研究的研究材料页面下载 <code>SHA256SUMS</code>、<code>SHA256SUMS.sig</code> 和你要核实的文件，将它们与 <code>allowed_signers</code> 放在同一个文件夹中，然后运行：
- **F6** (major, segment 18): After “重新下载,” the condition “如果仍然失败” can be read as referring to a second download failure. The condition for contacting the project is that the newly downloaded copy still fails verification.  
  Proposed fix: 从本网站上该研究的材料页面重新下载该文件；如果重新下载的文件仍未通过核实，请<a href="/contact/">告诉我们</a>。

## Could not verify

- The command blocks introduced by segments 14 and 15 were not supplied, so their preservation could not be checked.
