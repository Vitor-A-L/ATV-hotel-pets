async function chamarApi(caminho, opcoes) {
  const resposta = await fetch(`/api${caminho}`, opcoes);

  if (!resposta.ok) {
    throw new Error(`Falha na requisição (HTTP ${resposta.status}).`);
  }

  if (resposta.status !== 204) {
    return resposta.json();
  }
}

export function consultarApi(caminho) {
  return chamarApi(caminho);
}

export function cadastrarNaApi(caminho, dados) {
  return chamarApi(caminho, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(dados),
  });
}

export function excluirNaApi(caminho) {
  return chamarApi(caminho, { method: 'DELETE' });
}
