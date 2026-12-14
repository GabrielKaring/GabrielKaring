<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Gabriel Karing — Full-stack no SeuConte" src="assets/header-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/gabriel-karing-437738258/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Gabriel%20Karing-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"></a>
  <img alt="Luxclin fora de produção" src="https://img.shields.io/badge/Luxclin-fora%20de%20produ%C3%A7%C3%A3o-6e7781?style=for-the-badge">
  <a href="https://github.com/GabrielKaring/luxclin"><img alt="Visão geral do Luxclin" src="https://img.shields.io/badge/Luxclin-vis%C3%A3o%20geral-24292f?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

### Olá, eu sou o Gabriel 👋

Desenvolvedor full-stack no **SeuConte**, da Save Company, e graduando em **Engenharia de Software** na Católica de SC. Atuo nas três frentes do produto (API, web e app) e na automação do fluxo de trabalho do time no GitHub. Nos meus projetos, desenvolvo com um método de agentes de IA que eu criei.

---

## 💼 No SeuConte

SaaS que conecta escritórios de contabilidade às empresas clientes: gestão de carteira, monitoramento fiscal, open finance e atendimento em tempo real. Trabalho nos três repositórios do produto:

| Frente | O que eu faço | Stack |
|---|---|---|
| **API** | Regras de negócio, autenticação OAuth2, eventos em tempo real e testes automatizados | Laravel 12 · PHP 8.3 · Passport · Reverb · Pest |
| **Web** | Painel do escritório e do cliente, com BFF e sessão em cookie `httpOnly` | Next.js 16 · React 19 · TypeScript · TanStack Query |
| **App** | Aplicativo do cliente final, com protótipos de tela no runtime nativo | React Native · Expo · NativeWind |

## ⚙️ Automação do fluxo no GitHub

Desenhei a automação que leva o quadro de tarefas do time para o GitHub, com GitHub Actions e a API do Projects.

<details>
<summary><b>Ver o que a automação faz</b></summary>

- **O quadro se move sozinho** a partir do que acontece nos repositórios: branch criada, PR aberto, review pedido ou aprovado, merge na branch de release.
- **Todo PR aponta para uma tarefa.** Um *status check* barra o PR sem vínculo válido, e o PR é atribuído e classificado automaticamente.
- **Horas e dependências:** as horas lançadas nos comentários da issue são somadas no quadro, e quem estava bloqueado é avisado quando a tarefa que o travava fecha.
- **Métricas de fluxo toda semana:** relatório gerado sozinho com vazão, *lead time*, *cycle time*, retrabalho e horas.
- **Notas de entrega e de release** escritas automaticamente quando um marco fecha ou uma tarefa chega à release.
- **Padrões da organização:** um modelo único de tarefa (história, bug, spike) e de *pull request* para os três repositórios.

</details>

## 🧭 Método de desenvolvimento com agentes de IA

Criei um método ágil para desenvolver com agentes de IA sem abrir mão de rigor, e foi com ele que desenvolvi o Luxclin.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/method-dark.svg">
  <img alt="Ciclo de cada checkpoint: tarefa, plano aprovado, implementação, revisão e QA, commit humano" src="assets/method-light.svg" width="100%">
</picture>

- **Plano antes de código:** a tarefa é refinada, dividida em *checkpoints* pequenos e só começa depois da aprovação de uma pessoa.
- **Um checkpoint por vez:** cada um é implementado por um agente novo, com contexto limpo, enquanto quem coordena só planeja e decide.
- **TDD quando o repositório pede:** os testes são escritos e vistos falhando antes do código, e ficam num commit próprio no histórico.
- **Revisão e QA como portões:** os dois rodam em paralelo a cada checkpoint, e a aprovação fica presa ao diff que foi revisado. Qualquer edição depois disso invalida a aprovação, e a tarefa não pode ser dada como pronta sem os dois verdes.
- **Rigor proporcional ao risco:** a criticidade da mudança (de baixa a crítica) calibra a profundidade da revisão e dos testes. Há um fluxo expresso para mudanças sobre uma base já assentada.
- **O agente propõe, a pessoa decide:** quem faz o commit de cada checkpoint é sempre um humano.

## 🛠️ O que eu faço bem

Backend e arquitetura · frontend e mobile · entrega · qualidade · IA e dados · documentação.

<details>
<summary><b>Ver detalhes</b></summary>

- 🏗️ **Backend e arquitetura:** APIs REST em Laravel e FastAPI, sistemas multi-tenant, regras de negócio garantidas no banco (constraints, travas, transações) e não só na tela.
- 🖥️ **Frontend e mobile:** Next.js e React com TypeScript estrito, padrão BFF para manter o token longe do navegador, e apps em React Native com Expo.
- 🚀 **Entrega:** Docker, GitHub Actions com *quality gate*, deploy por imagem versionada com rollback automático, Sentry e monitoramento de saúde.
- 🧪 **Qualidade:** testes que exercitam regra de negócio, incluindo testes de concorrência, com cobertura mínima cobrada no *merge*.
- 🤖 **IA e dados:** do notebook ao serviço. Modelos preditivos com critério de aceite fixado antes da medição, MLOps e agentes de IA.
- 📐 **Documentação:** requisitos no formato IEEE 830 / ISO-IEC-IEEE 29148 e decisões registradas em ADRs.

</details>

---

## ✨ Em destaque: Luxclin

**Plataforma SaaS multi-tenant para gestão de clínicas de estética:** agenda, prontuário eletrônico, financeiro e portal do cliente. Esteve em produção de outubro a dezembro de 2026; hoje não está mais no ar, mas o código continua aberto.

<p>
  <img alt="Fora de produção, código aberto" src="https://img.shields.io/badge/fora%20de%20produ%C3%A7%C3%A3o-c%C3%B3digo%20aberto-6e7781?style=for-the-badge">
</p>

| Repositório | O que é | Stack |
|---|---|---|
| [**luxclin-backend**](https://github.com/GabrielKaring/luxclin-backend) | API REST: domínio, OAuth2, isolamento por clínica e integridade da agenda | Laravel 12 · PHP 8.4 · PostgreSQL 17 · Redis 7 |
| [**luxclin-frontend**](https://github.com/GabrielKaring/luxclin-frontend) | Aplicação web e portal do cliente, com BFF que guarda o token em cookie `httpOnly` | Next.js 15 · React 19 · TypeScript |
| [**luxclin-ml-service**](https://github.com/GabrielKaring/luxclin-ml-service) | Serviço preditivo em rede interna, com critério de aceite fixado antes da medição | Python · FastAPI |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/arch-dark.svg">
  <img alt="Duas reservas do mesmo horário ao mesmo tempo: uma recebe 201, a outra é recusada pelo banco com 409" src="assets/arch-light.svg" width="100%">
</picture>

**Decisões de engenharia que mais me orgulham**

- **Nenhum recurso é reservado duas vezes, mesmo sob concorrência.** A validação em PHP produz a mensagem para o usuário, travas de linha serializam as requisições, e quem garante de fato é uma *exclusion constraint* GiST no PostgreSQL. Um teste de concorrência prova isso.
- **Isolamento entre clínicas no modelo, não no controlador.** Um *global scope* filtra e carimba `clinic_id` em toda consulta.
- **Qualidade cobrada pelo pipeline.** O *merge* é bloqueado abaixo de 80% de cobertura global (90% em agenda e financeiro) e pelo *quality gate* do SonarCloud. O deploy é por imagem versionada por SHA, com rollback automático se a verificação de saúde falhar.
- **Decisões registradas.** 27 ADRs e 44 documentos de arquitetura versionados junto ao código.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="6.770 testes automatizados, 95% de cobertura na API, 1.054 commits, 27 ADRs" src="assets/stats-light.svg" width="100%">
</picture>

---

## 🧰 Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img alt="Stack: PHP, Laravel, TypeScript, Next.js, React, Expo, Python, FastAPI, PostgreSQL, Redis, Docker, GitHub Actions" src="assets/stack-light.svg" width="100%">
</picture>

## 📚 Outros projetos

- [**projeto-n3-mlops-hotel**](https://github.com/GabrielKaring/projeto-n3-mlops-hotel): análise preditiva e MLOps para prever cancelamento de reservas de hotel.
- [**agnoAI-Project**](https://github.com/GabrielKaring/agnoAI-Project): agente autônomo de P&D em sistemas de IA, com busca híbrida para evitar links alucinados.

---

## 🐍 Contribuições

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GabrielKaring/GabrielKaring/output/snake-dark.svg">
  <img alt="Animação de uma cobra percorrendo o gráfico de contribuições" src="https://raw.githubusercontent.com/GabrielKaring/GabrielKaring/output/snake.svg" width="100%">
</picture>
