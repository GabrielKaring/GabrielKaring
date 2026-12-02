### Olá, eu sou o Gabriel 👋

Graduando em **Engenharia de Software** na Católica de SC, trabalhando no **SeuConte**, da Save Company ([@Save-Automacoes](https://github.com/Save-Automacoes)). Eu construo software de ponta a ponta: modelo os dados, escrevo a API e a interface, monto o pipeline e coloco em produção numa VPS que eu mesmo opero.

**O que eu faço bem**

- 🏗️ **Backend e arquitetura:** APIs REST em Laravel e FastAPI, sistemas multi-tenant, regras de negócio garantidas no banco (constraints, travas, transações) e não só na tela.
- 🖥️ **Frontend:** Next.js e React com TypeScript estrito, padrão BFF para manter o token longe do navegador.
- 🚀 **Entrega:** Docker Compose, GitHub Actions com *quality gate*, deploy por imagem versionada e rollback automático, Sentry e *health check* do que roda em segundo plano.
- 🧪 **Qualidade:** testes que exercitam regra de negócio, incluindo testes de concorrência, com cobertura mínima cobrada no *merge*.
- 🤖 **IA e dados:** do notebook ao serviço. Modelos preditivos com critério de aceite fixado antes da medição, MLOps e agentes de IA.
- 📐 **Método:** requisitos no formato IEEE 830 / ISO-IEC-IEEE 29148, ADRs, um card por entrega e *pull request* revisado. Também uso agentes de IA no meu fluxo de desenvolvimento, com regras e revisão.

**Como eu penso:** uma garantia só vale quando está na camada mais baixa possível. A tela dá a mensagem boa, mas quem impede o erro é o banco.

---

## ✨ Em destaque: Luxclin

**Plataforma SaaS multi-tenant para gestão de clínicas de estética:** agenda, prontuário eletrônico, financeiro e portal do cliente. Em produção desde outubro de 2026.

<p>
  <a href="https://luxclin.app.br"><img alt="Acessar luxclin.app.br" src="https://img.shields.io/badge/em%20produ%C3%A7%C3%A3o-luxclin.app.br-c00000?style=for-the-badge"></a>
</p>

| Repositório | O que é | Stack |
|---|---|---|
| [**luxclin-backend**](https://github.com/GabrielKaring/luxclin-backend) | API REST: domínio, OAuth2, isolamento por clínica e integridade da agenda | Laravel 12 · PHP 8.4 · PostgreSQL 17 · Redis 7 |
| [**luxclin-frontend**](https://github.com/GabrielKaring/luxclin-frontend) | Aplicação web e portal do cliente, com BFF que guarda o token em cookie `httpOnly` | Next.js 15 · React 19 · TypeScript |
| [**luxclin-ml-service**](https://github.com/GabrielKaring/luxclin-ml-service) | Serviço preditivo em rede interna, com critério de aceite fixado antes da medição | Python · FastAPI |

**Decisões de engenharia que mais me orgulham**

- **Nenhum recurso é reservado duas vezes, mesmo sob concorrência.** A validação em PHP produz a mensagem para o usuário, travas de linha serializam as requisições, e quem garante de fato é uma *exclusion constraint* GiST no PostgreSQL. Um teste de concorrência prova isso.
- **Isolamento entre clínicas no modelo, não no controlador.** Um *global scope* filtra e carimba `clinic_id` em toda consulta.
- **Qualidade cobrada pelo pipeline.** O *merge* é bloqueado abaixo de 80% de cobertura global (90% em agenda e financeiro) e pelo *quality gate* do SonarCloud. O deploy é por imagem versionada por SHA, com rollback automático se a verificação de saúde falhar.
- **Decisões registradas.** 27 ADRs e 44 documentos de arquitetura versionados junto ao código.

`6.770 testes automatizados` · `95% de cobertura na API` · `1.054 commits` · `3 repositórios com CI/CD próprio`

---

## 🧰 Stack

![PHP](https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white)
![Laravel](https://img.shields.io/badge/Laravel-FF2D20?style=flat-square&logo=laravel&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

## 📚 Outros projetos

- [**projeto-n3-mlops-hotel**](https://github.com/GabrielKaring/projeto-n3-mlops-hotel): análise preditiva e MLOps para prever cancelamento de reservas de hotel.
- [**agnoAI-Project**](https://github.com/GabrielKaring/agnoAI-Project): agente autônomo de P&D em sistemas de IA, com busca híbrida para evitar links alucinados.
