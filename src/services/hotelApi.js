export async function consultarApi(caminho) {
  const resposta = await fetch(`/api${caminho}`);

  if (!resposta.ok) {
    throw new Error(`Falha na consulta (HTTP ${resposta.status}).`);
  }

  return resposta.json();
}
