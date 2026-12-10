# Radar Várzea Nova-BA

Site que mostra, com dados oficiais da Câmara Municipal de Várzea Nova-BA, o que cada vereador faz: presença nas sessões e propostas apresentadas.

- Fundo branco, linguagem simples, pensado para celular.
- Cada número linka para a fonte oficial.
- Sem nota, sem opinião, mesma regra para todos.

## Atualização automática

O GitHub Action `.github/workflows/update.yml` roda todo dia de madrugada (03:00 horário de Brasília).

- Coleta novamente os dados oficiais.
- Se a coleta vier incompleta ou estranha, **não publica** nada. O site continua com a última versão boa.
- Se passar na validação, atualiza e republica.

Para rodar manualmente: Actions → Atualizar dados da Câmara → Run workflow.
