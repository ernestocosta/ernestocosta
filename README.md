<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Ernesto Brito Costa, Full Stack Developer no Hospital Beneficente Portuguesa do Pará, em Belém. Ao lado do nome, uma grade de leitos com a ocupação mudando em tempo real.">
</picture>

## Construo os sistemas que o hospital usa no plantão.

Sou Full Stack Developer no Departamento de TI do **Hospital Beneficente Portuguesa do Pará**, em Belém. Meu trabalho é tirar processos do papel, da planilha e das telas legadas e colocar em sistemas web ligados ao **Oracle Soul MV**, o prontuário do hospital.

Quem usa: enfermagem, NIR, farmácia, faturamento, financeiro e diretoria. Cada sistema abaixo resolve uma rotina real, com login integrado ao MV e deploy por pipeline.

Engenheiro de Computação (CESUPA) · Cisco CCNAv7 · Pós Tech Full Stack Development (FIAP)

<br>

## Sistemas do hospital

### NIR Censo
O Núcleo Interno de Regulação precisava saber a ocupação dos leitos sem ligar ala por ala. O censo lê o Soul MV e mostra os leitos em tempo real, com acesso protegido para a diretoria fora da rede do hospital.

<sub><b>Em produção</b> · Oracle Soul MV · Docker · Nginx · GitLab CI</sub>
<!-- [LINK_REPO] NIR Censo -->

### Passagem de Plantão
A passagem de plantão da enfermagem era feita no formulário em papel. Agora a ala abre com os pacientes internados puxados do MV, o formulário chega pré-preenchido com dieta, pele e dispositivos a partir do registro SBAR, e o perfil de acesso sai do cadastro do MV no login.

<sub><b>Em produção</b> · React · TypeScript · Node.js · Express · Prisma · PostgreSQL · Oracle</sub>
<!-- [LINK_REPO] Passagem de Plantão -->

### BP Data Studio
Os indicadores do hospital dependiam de uma ferramenta de BI legada. O Studio substitui: painéis por setor sobre o Oracle MV e o TOTVS RM, consultas só de leitura e alertas por e-mail, Telegram e WhatsApp.

<sub><b>Em produção</b> · FastAPI · React · Vite · PostgreSQL · Oracle · SQL Server · n8n</sub>
<!-- [LINK_REPO] BP Data Studio -->

### Escala de Médicos
O controle de uso e cobrança dos consultórios médicos vivia numa planilha. O sistema registra escala, uso e repasse por competência, com login, sessão segura e autorização no servidor.

<sub><b>Em produção</b> · TanStack Start · React 19 · PostgreSQL · Oracle · Docker</sub>
<!-- [LINK_REPO] Escala de Médicos -->

### HBP NFS-e
Integração direta entre o Soul MV e a prefeitura de Belém: gera o RPS no padrão ABRASF 2.03, assina com certificado A1 e envia à SEFIN. O modelo de dados já está pronto para o IBS/CBS da reforma tributária.

<sub><b>Em homologação</b> · Python · FastAPI · Oracle · Docker</sub>
<!-- [LINK_REPO] HBP NFS-e -->

### OPME Gestão
Controle de estoque de órteses, próteses e materiais especiais ligado ao Soul MV, validado em ambiente isolado antes de tocar o banco de produção.

<sub><b>Em desenvolvimento</b> · TypeScript · Oracle Soul MV · Docker</sub>
<!-- [LINK_REPO] OPME Gestão -->

> Os repositórios desses sistemas estão sendo publicados aos poucos, com autorização do hospital, sem credenciais nem dados de pacientes.

<br>

## Como eu construo

| Camada | Ferramentas |
|:--|:--|
| Interface | TypeScript, React, TanStack Start, Vite, Tailwind |
| Serviços | Node.js, Express, FastAPI, Prisma |
| Dados | PostgreSQL, Oracle (Soul MV), SQL Server (TOTVS RM) |
| Entrega | Docker, Nginx, GitLab CI/CD com runners próprios |

O padrão que repito nos sistemas do hospital: login validado no MV, Oracle só para leitura e deploy por pipeline, sem cópia manual de arquivo no servidor.

<br>

## Fora do hospital

**[QuimiPort](https://github.com/ernestocosta/quimiport)** · API de gestão de cargas químicas em porto, com modelagem DDD, observabilidade e CI. Tech Challenge da Pós Tech FIAP.<br>
<sub>Node.js · TypeScript · Docker · GitHub Actions</sub>

**[WZ-Risk API](https://github.com/ernestocosta/-WZ-Risk-API)** · API de análise de risco.<br>
<sub>Python · FastAPI · Pydantic</sub>

**[Classificação de câncer de mama](https://github.com/ernestocosta/breast-cancer-classification-mlp)** · Comparação entre MLP, Random Forest e SVM.<br>
<sub>Python · scikit-learn</sub>

<br>

---

<img src="./assets/monogram.svg" width="40" height="40" alt="Monograma EC">

<sub>Belém, PA</sub><br>
<sub>
[ernestocosta.com](https://ernestocosta.com) · [LinkedIn](https://linkedin.com/in/ernestobritocosta) · [costaernesto710@gmail.com](mailto:costaernesto710@gmail.com)</sub>
