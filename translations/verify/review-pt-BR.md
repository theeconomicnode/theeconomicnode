# Translation review: /pt/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c7cadfab41a743e1d75e2096baf21b120efee84e87acf95e895306e11150f85c`; 12557 tokens in, 1819 out; about $0.02.

## Verdict

Somente após as correções abaixo. A descrição precisa identificar a chave pública como a chave de assinatura, e as instruções precisam deixar claro que a assinatura da lista deve ser validada com sucesso antes de se concluir que um arquivo veio do The Economic Node sem alterações.

## Findings

- **F1** (major, segment 2): “Com a nossa chave pública” omite “signing”: a descrição não identifica a chave pública como a chave de assinatura do The Economic Node.  
  Proposed fix: Como verificar se um arquivo de dados, de código ou de protocolo de um estudo veio mesmo do The Economic Node e não foi alterado, usando nossa chave pública de assinatura.
- **F2** (critical, segment 7): “Uma lista que se verifica” não deixa claro que a assinatura da lista precisa ser validada com sucesso. Apenas encontrar a impressão digital na lista não basta para concluir que o arquivo veio do The Economic Node sem alterações. Além disso, “todos os arquivos com a sua impressão digital” não deixa claro que há uma impressão digital para cada arquivo.  
  Proposed fix: Os materiais de pesquisa de cada estudo incluem <code>SHA256SUMS</code>, uma lista de todos os arquivos com a respectiva impressão digital SHA-256 de cada um, e <code>SHA256SUMS.sig</code>, nossa assinatura dessa lista. Um arquivo cuja impressão digital consta de uma lista cuja assinatura foi validada com sucesso veio de nós sem alteração. A assinatura cobre os arquivos, não a página web ao redor deles.
- **F3** (major, segment 9): “A chave na forma que a verificação abaixo lê” não identifica claramente o formato que a verificação aceita, e “a chave simples” pode sugerir uma chave diferente, em vez da mesma chave fornecida por si só.  
  Proposed fix: Baixe <a href="/allowed_signers" download>allowed_signers</a> (a chave no formato aceito pela verificação abaixo) ou <a href="/signing-key.pub" download>signing-key.pub</a> (o arquivo que contém apenas a chave). A impressão digital da chave é:

## Could not verify

- Os comandos anunciados no fim dos segmentos 14 e 15 não aparecem no material fornecido, por isso não foi possível verificar se foram preservados na tradução.
